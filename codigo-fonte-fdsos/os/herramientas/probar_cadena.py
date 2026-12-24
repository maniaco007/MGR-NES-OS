#!/usr/bin/env python3
"""probar_cadena.py --bios BIOS.bin --rbf 255.RBF --trabajo DIR — MGR NES OS, modo cadena (src/cadena.s), con la BIOS
real en el modelo de terceiros/openfirmware-n8/tools/bios.

El módulo de FDS del menu MGR deja la imagen de EDFC/FDSOS.BIN en $8000 con cad_modo = 1 y cad_clus = cluster del
.fds, y salta a $8000 como la BIOS. Aquí la BIOS arranca ese mismo OS.BIN y después se ponen los dos campos.
Comprueba: lanza el .fds sin pasar por el menú, con el EDFC/MAPS/248.RBF; al RESET guarda el disco en el .fds y
vuelve a la BIOS (reg 9 = 0), que carga otra vez el EDFC/OS.BIN. Sin 248.RBF: el mensaje y, al RESET, la BIOS.
Necesita mtools, mkfs.fat y sfdisk (WSL)."""
import argparse, os, pathlib, shutil, struct, subprocess, sys, zlib

RAIZ = pathlib.Path(__file__).resolve().parents[2]                 # ferramentas/fdsos
OF = RAIZ / 'tools'                                               # tools/bios y tools/fds del v1.2.0
sys.path.insert(0, str(OF / 'bios'))
sys.path.insert(0, str(OF / 'fds'))
from maquina import Maquina, SD   # noqa: E402
import fds as fdsmod              # noqa: E402

p = argparse.ArgumentParser()
p.add_argument('--bios', required=True)
p.add_argument('--rbf', required=True)
p.add_argument('--trabajo', required=True)
a = p.parse_args()
t = pathlib.Path(a.trabajo)
t.mkdir(parents=True, exist_ok=True)
os.environ.setdefault('MTOOLS_SKIP_CHECK', '1')
bios = pathlib.Path(a.bios).read_bytes()
OSB = (RAIZ / 'os/build/OS.BIN').read_bytes()
etiquetas = {}
for linea in (RAIZ / 'os/build/os.lbl').read_text().splitlines():
    x = linea.split()
    etiquetas[x[2][1:]] = int(x[1], 16)
CAD_MODO, CAD_CLUS = etiquetas['cad_modo'], etiquetas['cad_clus']
PART = 8192 * 512

fallos = []
def comprobar(cond, texto):
    print(('ok    ' if cond else 'FALLO ') + texto)
    if not cond:
        fallos.append(texto)

def forzar_crc(datos, pos, objetivo):
    """datos[pos:pos+4] cambiados para que zlib.crc32 == objetivo (como probar_os.py)."""
    d = bytearray(datos)
    d[pos:pos + 4] = bytes(4)
    base, base_v = zlib.crc32(d), {}
    for b in range(32):
        e = bytearray(d)
        e[pos + b // 8] ^= 1 << (b % 8)
        v, m = zlib.crc32(e) ^ base, 1 << b
        while v:
            h = v.bit_length() - 1
            if h not in base_v:
                base_v[h] = (v, m)
                break
            v ^= base_v[h][0]
            m ^= base_v[h][1]
    meta, x = objetivo ^ base, 0
    for h in sorted(base_v, reverse=True):
        if meta >> h & 1:
            meta ^= base_v[h][0]
            x ^= base_v[h][1]
    d[pos:pos + 4] = x.to_bytes(4, 'little')
    assert zlib.crc32(d) == objetivo
    return bytes(d)

def cara(codigo, n, semilla):
    b1 = bytes([1]) + fdsmod.FIRMA + bytes([0x01]) + codigo + b' ' + bytes([1, n, 0, 0, 0, 0x0F]) + bytes([0xFF] * 5)
    b1 = b1 + bytes(56 - len(b1))
    datos = bytes((i * 13 + semilla) & 0xFF for i in range(3000))
    c = b1 + bytes([2, 1]) + bytes([3, 0, 0]) + b'PROGRAMA' + bytes([0, 0x60, len(datos) & 0xFF, len(datos) >> 8, 0])
    c += bytes([4]) + datos
    return c + bytes((i * 7 + semilla) & 0xFF for i in range(fdsmod.CARA - len(c)))

RELLENO = bytes((i * 101 + 3) & 0xFF for i in range(8192))           # no es la BIOS: datos propios con su CRC
BIOS_FDS = forzar_crc(RELLENO, 100, [c for c, b in fdsmod.BIOS.items() if b[1] == 'si'][0])
CARAS = [cara(b'MGR', 0, 3), cara(b'MGR', 1, 9)]
FDS = b'FDS\x1a' + bytes([2]) + bytes(11) + b''.join(CARAS)
RBF248 = bytes((i * 11 + 5) & 0xFF for i in range(40000))

def imagen(nombre, con_rbf=True):
    edfc = t / 'edfc'
    edfc.mkdir(exist_ok=True)
    shutil.copy(RAIZ / 'os/build/OS.BIN', edfc / 'OS.BIN')
    shutil.copy(a.rbf, edfc / '255.RBF')
    shutil.copy(RAIZ.parents[1] / 'base-fabrica/EDFC/MAPROUT.BIN', edfc / 'MAPROUT.BIN')   # o do cartão MGR (254 -> 254)
    img = t / nombre
    subprocess.run(['sh', str(OF / 'bios/hacer_sd.sh'), str(img), '32', 'si', str(edfc)], check=True,
                   stdout=subprocess.DEVNULL)
    arch = [('EDFC/FDSOS.BIN', OSB), ('EDFC/DISKSYS.ROM', BIOS_FDS), ('DISCO.FDS', FDS)]
    if con_rbf:
        arch.append(('EDFC/MAPS/248.RBF', RBF248))
    for n, d in arch:
        (t / 'tmp.bin').write_bytes(d)
        subprocess.run(['mcopy', '-i', f'{img}@@{PART}', str(t / 'tmp.bin'), f'::{n}'], check=True)
    return img.read_bytes()

def cluster(img, nombre11):
    """Primer clúster de una entrada de la raíz de la FAT32 de la partición."""
    b = img[PART:PART + 512]
    bps, spc, rsv, nf = struct.unpack_from('<HBHB', b, 11)
    fsz, raiz = struct.unpack_from('<I', b, 36)[0], struct.unpack_from('<I', b, 44)[0]
    ini = PART + (rsv + nf * fsz + (raiz - 2) * spc) * bps
    for k in range(0, spc * bps, 32):
        e = img[ini + k:ini + k + 32]
        if e[:11] == nombre11:
            return struct.unpack_from('<H', e, 20)[0] << 16 | struct.unpack_from('<H', e, 26)[0]
    raise KeyError(nombre11)

def leer(m, ruta):
    (t / 'part.img').write_bytes(bytes(m.sd.img[PART:]))
    f = t / 'sacado.bin'
    f.unlink(missing_ok=True)
    subprocess.run(['mcopy', '-n', '-i', str(t / 'part.img'), f'::{ruta}', str(f)], check=True)
    return f.read_bytes()

def en_bios(m):
    return not m.bios_off() and m.cpu.pc >= 0xC000

def arrancar_cadena(img):
    """La BIOS arranca el OS.BIN (= FDSOS.BIN) y se ponen los campos del modo cadena, como el módulo del menu MGR."""
    m = Maquina(bios, SD(img, sdhc=True))
    ok = m.arrancar_bios() == 'parada' and m.cpu.pc == 0x8000
    c = cluster(img, b'DISCO   FDS')
    m.prgram[0x18000 | (CAD_MODO & 0x7FFF)] = 1
    m.prgram[0x18000 | (CAD_CLUS & 0x7FFF):0x18000 | ((CAD_CLUS + 4) & 0x7FFF)] = c.to_bytes(4, 'little')
    m.n_cfg = len(m.fpga_cfgs)                    # a BIOS já configurou o 255.RBF
    return m, ok, c

# Lo que el OS de fábrica tiene en el banco 8 (con pila): registro del último juego y opciones, cada uno con su firma.
CFG = bytes.fromhex('55aa00ff') + bytes(range(1, 75)) + bytes.fromhex('0001010004001418' '55aa00ff')
def poner_cfg(m):
    m.prgram[0x11A40:0x11B4B] = b'\x77' * 0x10B
    m.prgram[0x11B4B:0x11B4B + len(CFG)] = CFG
def cfg_bien(m):
    return bytes(m.prgram[0x11A40:0x11B4B + len(CFG)]) == bytes(0x10B) + CFG

# ---------------------------------------------------------------- 1. lanzar el .fds y guardarlo al RESET
img = imagen('cad1.img')
m, ok, c = arrancar_cadena(img)
poner_cfg(m)
comprobar(ok, f'la BIOS salta a $8000 (cad_modo ${CAD_MODO:04X}, cad_clus ${CAD_CLUS:04X} = {c})')
r = m.correr(60_000_000, lambda m: m.mapper != 0xFF, nmi_cada=9000)
comprobar(r == 'parada' and m.mapper == 254, f'lanza el .fds sin pasar por el menú: reg 131 = 254 ({r}, {m.mapper})')
comprobar(cfg_bien(m), 'durante el juego, las opciones del OS de fábrica siguen en el banco 8 (vale apagar la consola)')
cfg = m.fpga_cfgs[m.n_cfg:]
comprobar(len(cfg) == 1 and bytes(cfg[-1][:len(RBF248)]) == RBF248, 'el FPGA recibe el EDFC/MAPS/248.RBF')
mk = m.prgram[0x10180:0x10180 + 22]
comprobar(mk[:5] == b'N8FD\x01' and mk[5:9] == b'\xff' * 4 and int.from_bytes(mk[10:14], 'little') == c
          and int.from_bytes(mk[14:18], 'little') == len(FDS),
          f'marca N8FD: sin entrada (LBA $FFFFFFFF), clúster {c}, tamaño {len(FDS)} sacado de la cadena ({mk.hex()})')
comprobar(not m.sd.escrituras and m.prgram[0x18000 | (CAD_MODO & 0x7FFF)] == 2, 'la SD solo se lee; cad_modo = 2')
cambios = [fdsmod.cambiar_cara(x)[1] for x in CARAS]
m.prgrom[0x10000 + 65499] ^= 0x5A                                      # el juego escribe en la cara 2
caras = [bytes(m.prgrom[k * 0x10000:k * 0x10000 + fdsmod.CARA]) for k in range(2)]
esperado = FDS[:16] + b''.join(fdsmod.deshacer_cara(x, cambios[k]) for k, x in enumerate(caras))
m.reset_consola()
r = m.correr(80_000_000, en_bios, nmi_cada=9000)
comprobar(r == 'parada', f'al RESET vuelve a la BIOS del cartucho (reg 9 = 0, PC ${m.cpu.pc:04X})')
comprobar(cfg_bien(m), 'y al volver a la BIOS, también')
comprobar(leer(m, 'DISCO.FDS') == esperado and esperado != FDS, 'el .fds de la SD = el disco con lo que escribió el juego')
comprobar(m.prgram[0x10180:0x10184] != b'N8FD', 'la marca N8FD se borra')
m.mapper = 0xFF
r = m.correr(4_000_000, lambda m: m.bios_off() and 0x8000 <= m.cpu.pc < 0xFC00)
comprobar(r == 'parada' and m.cpu.pc == 0x8000 and bytes(m.prgram[0x18000:0x1FB00]) == OSB[0x4000:0x4000 + 0x7B00],
          'la BIOS vuelve a cargar el EDFC/OS.BIN (el menu MGR en la tarjeta real) y salta a $8000')

# ---------------------------------------------------------------- 2. sin 248.RBF: el aviso y, al RESET, la BIOS
img = imagen('cad2.img', con_rbf=False)
m, ok, c = arrancar_cadena(img)
poner_cfg(m)
m.correr(6_000_000, nmi_cada=9000)
pan = m.pantalla()
comprobar(m.mapper == 0xFF and len(m.fpga_cfgs) == m.n_cfg and '248' in pan, f'sin 248.RBF: el menú lo dice ({[l for l in pan.splitlines() if "248" in l]})')
m.reset_consola()
r = m.correr(20_000_000, en_bios, nmi_cada=9000)
comprobar(cfg_bien(m), 'y las opciones siguen ahí')
comprobar(r == 'parada' and not m.sd.escrituras, 'al RESET vuelve a la BIOS, sin escribir en la SD')

print(f'\n{len(fallos)} fallos' if fallos else '\nTODO BIEN')
sys.exit(1 if fallos else 0)
