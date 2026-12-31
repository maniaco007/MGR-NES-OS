#!/usr/bin/env python3
"""probar_cadena.py --bios BIOS.bin --rbf 255.RBF --trabajo DIR — MGR NES OS, modo cadena (src/cadena.s), con la BIOS
real en el modelo de terceiros/openfirmware-n8/tools/bios.

El módulo de FDS del menu MGR deja la imagen de EDFC/FDSOS.BIN en $8000 con cad_modo = 1 y cad_clus = cluster del
.fds, y salta a $8000 como la BIOS. Aquí la BIOS arranca ese mismo OS.BIN y después se ponen los dos campos.
Comprueba: lanza el .fds sin pasar por el menú, con el EDFC/MAPS/248.RBF; al RESET guarda el disco en el .fds y
vuelve a la BIOS (reg 9 = 0), que carga otra vez el EDFC/OS.BIN. Sin 248.RBF: el mensaje y, al RESET, la BIOS.
Un .nes (mapper 5) con «Salvar estado» en Sí: save states con el nombre del registro, las teclas y el idioma del menu MGR;
el registro, las opciones y la PRG-RAM siguen ahí al volver (por RESET y por el menú dentro del juego).
Necesita mtools, mkfs.fat y sfdisk (WSL)."""
import argparse, os, pathlib, shutil, struct, subprocess, sys, zlib

RAIZ = pathlib.Path(__file__).resolve().parents[2]                 # ferramentas/fdsos
OF = RAIZ / 'tools'                                               # tools/bios y tools/fds del v1.2.0
sys.path.insert(0, str(OF / 'bios'))
sys.path.insert(0, str(OF / 'fds'))
from maquina import Maquina, SD, solo_es   # noqa: E402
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
CAD_MODO, CAD_CLUS, CAD_TAM = (etiquetas[n] for n in ('cad_modo', 'cad_clus', 'cad_tam'))
PART = 8192 * 512
MAPROUT = (RAIZ.parents[1] / 'terceiros/openfirmware-beta7/x/OpenFirmware-N8-v1.3.0-beta7/SD/EDFC/MAPROUT.BIN').read_bytes()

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
    CON = RAIZ / 'os/build'
    arch = [('EDFC/FDSOS.BIN', OSB), ('EDFC/FDSOSX.BIN', (CON / 'OSX.BIN').read_bytes()), ('EDFC/FDSLANG.BIN', (CON / 'LANG.BIN').read_bytes()),
            ('EDFC/FDSNSF.BIN', (CON / 'NSFPLAY.BIN').read_bytes()), ('EDFC/FDSROUT.BIN', bytes(MAPROUT)),
            ('EDFC/DISKSYS.ROM', BIOS_FDS), ('DISCO.FDS', FDS)]
    if con_rbf:
        arch.append(('EDFC/MAPS/248.RBF', RBF248))
    for n, d in arch:
        (t / 'tmp.bin').write_bytes(d)
        subprocess.run(['mcopy', '-i', f'{img}@@{PART}', str(t / 'tmp.bin'), f'::{n}'], check=True)
    return img.read_bytes()

def cluster(img, nombre11):
    """Primer clúster y tamaño de una entrada de la raíz de la FAT32 de la partición."""
    b = img[PART:PART + 512]
    bps, spc, rsv, nf = struct.unpack_from('<HBHB', b, 11)
    fsz, raiz = struct.unpack_from('<I', b, 36)[0], struct.unpack_from('<I', b, 44)[0]
    ini = PART + (rsv + nf * fsz + (raiz - 2) * spc) * bps
    for k in range(0, spc * bps, 32):
        e = img[ini + k:ini + k + 32]
        if e[:11] == nombre11:
            return struct.unpack_from('<H', e, 20)[0] << 16 | struct.unpack_from('<H', e, 26)[0], struct.unpack_from('<I', e, 28)[0]
    raise KeyError(nombre11)

def leer(m, ruta):
    (t / 'part.img').write_bytes(bytes(m.sd.img[PART:]))
    f = t / 'sacado.bin'
    f.unlink(missing_ok=True)
    subprocess.run(['mcopy', '-n', '-i', str(t / 'part.img'), f'::{ruta}', str(f)], check=True)
    return f.read_bytes()

def en_bios(m):
    return not m.bios_off() and m.cpu.pc >= 0xC000

def poner_cadena(m, img, nombre11, sin_tam=False):
    """Lo que deja el módulo del menu MGR en la imagen, antes de saltar a $8000."""
    c, tam = cluster(img, nombre11)
    if sin_tam or nombre11.endswith((b'NES', b'FDS')): tam = 0    # el menu MGR solo da el tamaño de los .unif y .nsf
    for dir_, v, n in ((CAD_MODO, 1, 1), (CAD_CLUS, c, 4), (CAD_TAM, tam, 4)):
        m.prgram[0x18000 | (dir_ & 0x7FFF):0x18000 | ((dir_ & 0x7FFF) + n)] = v.to_bytes(n, 'little')
    m.n_cfg = len(m.fpga_cfgs)                    # a BIOS já configurou o 255.RBF
    return c

def arrancar_cadena(img):
    """La BIOS arranca el OS.BIN (= FDSOS.BIN) y se ponen los campos del modo cadena, como el módulo del menu MGR."""
    m = Maquina(bios, SD(img, sdhc=True))
    ok = m.arrancar_bios() == 'parada' and m.cpu.pc == 0x8000
    c = poner_cadena(m, img, b'DISCO   FDS', sin_tam=True)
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
comprobar(r == 'parada' and m.cpu.pc == 0x8000 and bytes(m.prgram[0x18000:0x1FB00]) == OSB[0x6000:0x6000 + 0x7B00],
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

# ---------------------------------------------------------------- 3. un .nes con save states (mapper 5, como Castlevania III)
# El juego de prueba y las pulsaciones son los de probar_ss.py (que es un programa entero: se toman sus trozos).
fuente = (pathlib.Path(__file__).parent / 'probar_ss.py').read_text(encoding='utf-8')
def trozo(ini, fin):
    i = fuente.index(ini)
    return fuente[i:fuente.index(fin, i)]
exec(trozo('def ensamblar(', '# ------------------------------------------------------------------ la SD')
     + trozo('NMI_CADA = 3000', 'def ss_reg(') + trozo('def pantalla_ss(', '# =====') + trozo('def rom_sin_prgram(', 'imgs10b'))

NOMBRE = "Castlevania III - Dracula's Curse (USA)"
def imagen_nes(nombre, rom):
    imagen(nombre)
    img = t / nombre
    for n, d in (('EDFC/MAPS/103.RBF', RBF248), (NOMBRE + '.nes', rom)):
        (t / 'tmp.bin').write_bytes(d)
        subprocess.run(['mcopy', '-o', '-i', f'{img}@@{PART}', str(t / 'tmp.bin'), f'::{n}'], check=True)
    return img.read_bytes()

def cadena_nes(img, ss=1, teclas=(0x14, 0x18), lang=0x04, pila=0, corto=b'CASTLE~1NES', nombre=None):
    m = Maquina(bios, SD(img, sdhc=True))
    ok = m.arrancar_bios() == 'parada' and m.cpu.pc == 0x8000
    c = poner_cadena(m, img, corto)
    reg = bytearray(b'\x77' * 0x10B)
    reg[0:10] = c.to_bytes(4, 'little') + bytes(4) + bytes([pila, 0])
    n = (nombre or NOMBRE + '.nes').encode() + b'\0'
    reg[10:10 + len(n)] = n
    cfg = bytearray(CFG)
    cfg[0x7B9D - 0x7B4B:0x7BA1 - 0x7B4B] = bytes([lang, ss, *teclas])
    m.banco8 = bytes(reg + cfg)
    m.prgram[0x11A40:0x11A40 + len(m.banco8)] = m.banco8
    m.prgram[0:0x2000] = bytes((i * 29 + 7) & 0xFF for i in range(0x2000))       # la partida que cargó el menu MGR
    r = m.correr(60_000_000, solo_es(lambda m: m.mapper != 0xFF), nmi_cada=9000)
    return m, ok and r == 'parada'
def banco8_bien(m):
    return bytes(m.prgram[0x11A40:0x11A40 + len(m.banco8)]) == m.banco8

SST = f'EDFC/STATES/{NOMBRE}.sst'
img5 = imagen_nes('cad3.img', rom_sin_prgram(5))
m, ok = cadena_nes(img5, pila=2)
partida = bytes(m.prgram[0:0x2000])
comprobar(ok and m.mapper == 5, f'.nes: se lanza sin pasar por el menú (mapper {m.mapper})')
comprobar(m.fpga.get(144) == 1 and list(m.ss_combos) == [0x14, 0x18, 0x28], f'.nes: motor en marcha y teclas del menu MGR ({m.fpga.get(144)}, {m.ss_combos})')
comprobar(banco8_bien(m), '.nes: registro y opciones del menu MGR intactos durante el juego')
comprobar(partida == bytes((i * 29 + 7) & 0xFF for i in range(0x2000)), '.nes: la PRG-RAM con la partida, sin tocar')
m.correr(3000)
fotogramas(m, 5)
pulsar(m, 0x14)
fotogramas(m, 2)
v = m.ram[0x12]
d = leer(m, SST)
comprobar(d[:4] == b'N8ST' and d[5] == 5, f'.nes: Abajo+Start guarda en {SST} ({d[:10].hex()})')
fotogramas(m, 40)
antes = m.ram[0x12]
pulsar(m, 0x18)
fotogramas(m, 2)
comprobar((antes - v) & 0xFF >= 39 and (m.ram[0x12] - v) & 0xFF <= 2, f'.nes: Arriba+Start vuelve al punto guardado ({v}, {antes}, {m.ram[0x12]})')
comprobar(banco8_bien(m), '.nes: y registro y opciones siguen intactos')
fotogramas(m, 5)
fotogramas(m, 3, 0x28)
pan = pantalla_ss(m)
comprobar('Voltar' in pan, f'.nes: el menú dentro del juego, en portugués\n{pan}')
m2 = m
m, ok = cadena_nes(img5, lang=0x84, pila=2)
m.correr(3000); fotogramas(m, 5); fotogramas(m, 3, 0x28)
pan = pantalla_ss(m)
comprobar('Voltar' not in pan and 'ack' in pan, f'.nes: y en inglés con el menu MGR en inglés\n{pan}')
for _ in range(6):                             # hasta «volver al menú del OS» (la última)
    if [l for l in pan.splitlines() if '▶' in l and 'menu' in l.lower()]:
        break
    m.pad = 0x04; m.correr(3000); m.pad = 0; m.correr(3000)
    pan = m.pantalla()
m.pad = 0x80
r = m.correr(80_000_000, en_bios, nmi_cada=9000)
m.pad = 0
comprobar(r == 'parada', f'.nes: volver al menú desde el juego: a la BIOS (PC ${m.cpu.pc:04X})')
comprobar(banco8_bien(m) and bytes(m.prgram[0:0x2000]) == partida, '.nes: con el registro, las opciones y la partida para el OS de fábrica')
m = m2
m.reset_consola()
r = m.correr(80_000_000, en_bios, nmi_cada=9000)
comprobar(r == 'parada' and banco8_bien(m) and bytes(m.prgram[0:0x2000]) == partida, '.nes: RESET con el menú abierto: a la BIOS, con todo intacto')
m, ok = cadena_nes(img5, teclas=(0x28, 0x24))
comprobar(ok and list(m.ss_combos) == [0x28, 0x24, 0x22], f'.nes: si las teclas chocan con la del menú, otra ({m.ss_combos})')
m, ok = cadena_nes(img5, ss=0)
comprobar(ok and not m.fpga.get(144, 0) & 1 and banco8_bien(m), '.nes: con «Salvar estado» en No, sin motor')
m.reset_consola()
r = m.correr(80_000_000, en_bios, nmi_cada=9000)
comprobar(r == 'parada' and banco8_bien(m) and not m.sd.escrituras, '.nes: RESET: a la BIOS, sin escribir en la SD')

# ---------------------------------------------------------------- 4. un .fds con «Salvar estado» en Sí: el motor, y el disco se guarda igual
img = imagen('cad4.img')
m, ok, c = arrancar_cadena(img)
poner_cfg(m)
m.prgram[0x11A4A:0x11A54] = b'DISCO.fds\0'
m.prgram[0x11B9E] = 1
cfg_ss = bytes(m.prgram[0x11B4B:0x11B4B + len(CFG)])
def cfg_ss_bien():
    return bytes(m.prgram[0x11A40:0x11B4B + len(CFG)]) == bytes(0x10B) + cfg_ss
r = m.correr(60_000_000, lambda m: m.mapper != 0xFF, nmi_cada=9000)
comprobar(r == 'parada' and m.mapper == 254 and m.fpga.get(144) == 1 and list(m.ss_combos) == [0x14, 0x18, 0x28],
          f'.fds con save states: motor en marcha y teclas del menu MGR ({m.fpga.get(144)}, {m.ss_combos})')
comprobar(cfg_ss_bien() and set(leer(m, 'EDFC/STATES/DISCO.sst')) == {0xFF}, '.fds: DISCO.sst creado; opciones intactas y registro vacío')
m.prgrom[0x10000 + 65499] ^= 0x5A
caras = [bytes(m.prgrom[k * 0x10000:k * 0x10000 + fdsmod.CARA]) for k in range(2)]
esperado = FDS[:16] + b''.join(fdsmod.deshacer_cara(x, cambios[k]) for k, x in enumerate(caras))
m.reset_consola()
r = m.correr(80_000_000, en_bios, nmi_cada=9000)
comprobar(r == 'parada' and cfg_ss_bien() and leer(m, 'DISCO.FDS') == esperado, '.fds: al RESET guarda el disco y vuelve a la BIOS')

# ---------------------------------------------------------------- 5. UNIF, NSF y NSFe: datos en la SRAM, el RBF que toca, y vuelta con RESET
def bloque(cc, d):
    return cc + len(d).to_bytes(4, 'little') + d
PRG, CHR = bytes((i * 7 ^ i >> 6) & 0xFF for i in range(0x20000)), bytes((i * 5 ^ i >> 5) & 0xFF for i in range(0x20000))
UNIF = b'UNIF' + bytes([7]) + bytes(27) + bloque(b'MAPR', b'NES-TLROM\0') + bloque(b'DINF', bytes(204)) + bloque(b'BATR', b'\x01') \
    + bloque(b'PRG0', PRG) + bloque(b'CHR0', CHR)
DATOS = bytes((7 * i + (i >> 8)) & 0xFF for i in range(20000))
def nsf(chips):
    return b'NESM\x1a\x01\x05\x01' + bytes([0x00, 0x80, 0x00, 0x80, 0x03, 0x80]) + b'MUSICA'.ljust(96, b'\0') + bytes([0x1A, 0x41]) + bytes(8) \
        + bytes([0x20, 0x4E, 0, chips]) + bytes(4) + DATOS
def bloque_e(cc, d):                              # el NSFe, al revés: la longitud y el nombre
    return len(d).to_bytes(4, 'little') + cc + d
NSFE = b'NSFE' + bloque_e(b'INFO', bytes([0x00, 0x80, 0x00, 0x80, 0x03, 0x80, 0, 0, 3, 1])) + bloque_e(b'DATA', DATOS) + bloque_e(b'NEND', b'')
def rbf(n):
    return bytes((i * n + 5) & 0xFF for i in range(20000))
img = imagen('cad5.img')
for n, d in [(f'EDFC/MAPS/{k}.RBF', rbf(k)) for k in (100, 101, 102, 107, 108, 109, 124)] + [('JOGO.UNF', UNIF), ('MUSICA.NSF', nsf(0)), ('VRC7.NSF', nsf(2)), ('N106.NSF', nsf(16)),
                                                                                    ('CINCOB.NSF', nsf(0x20)), ('MIX.NSF', nsf(3)), ('LISTA.NSF', NSFE)]:
    (t / 'tmp.bin').write_bytes(d)
    subprocess.run(['mcopy', '-o', '-i', f"{t / 'cad5.img'}@@{PART}", str(t / 'tmp.bin'), f'::{n}'], check=True)
img = (t / 'cad5.img').read_bytes()

m, ok = cadena_nes(img, corto=b'JOGO    UNF', nombre='Jogo Unif.unf')
comprobar(ok and m.mapper == 4, f'UNIF: se lanza ({m.mapper})')
comprobar(bytes(m.prgrom[:len(PRG)]) == PRG and bytes(m.chr[:len(CHR)]) == CHR, 'UNIF: la PRG y la CHR, byte a byte')
comprobar(bytes(m.fpga_cfgs[-1][:20000]) == rbf(MAPROUT[4]) and banco8_bien(m), f'UNIF: con el {MAPROUT[4]}.RBF; registro y opciones enteros')
comprobar(m.fpga.get(144) == 1, 'UNIF: y con save states')
m.prgram[0:0x2000] = pila = bytes((i * 31 + 1) & 0xFF for i in range(0x2000))
m.reset_consola()
r = m.correr(80_000_000, en_bios, nmi_cada=9000)
comprobar(r == 'parada' and banco8_bien(m), 'UNIF: RESET: a la BIOS, sin quedarse en el aviso')
comprobar(leer(m, 'EDFC/SAVE/Jogo Unif.srm') == pila, 'UNIF: la partida con pila, en EDFC/SAVE/Jogo Unif.srm')

for corto, nombre, chip in ((b'MUSICA  NSF', 'Musica.nsf', 107), (b'VRC7    NSF', 'Vrc7.nsf', 108), (b'N106    NSF', 'N106.nsf', 107),
                            (b'CINCOB  NSF', '5B.nsf', 107), (b'MIX     NSF', 'Mix.nsf', 124), (b'LISTA   NSF', 'Lista.nsfe', 107)):
    m, ok = cadena_nes(img, corto=corto, nombre=nombre)
    p_ = bytes(m.prgrom)
    comprobar(ok and DATOS in p_, f'{nombre}: se lanza, con todos sus datos (mapper {m.mapper})')
    comprobar(bytes(m.fpga_cfgs[-1][:20000]) == rbf(chip), f'{nombre}: con el {chip}.RBF ({[k for k in (107, 108, 109, 124) if bytes(m.fpga_cfgs[-1][:20000]) == rbf(k)]})')
    comprobar(p_[0x7E000:0x7E100] == (RAIZ / 'os/build/nsf_pt/banco.bin').read_bytes()[:0x100] and banco8_bien(m), f'{nombre}: el reproductor en portugués; registro y opciones enteros')
    m.reset_consola()
    r = m.correr(80_000_000, en_bios, nmi_cada=9000)
    comprobar(r == 'parada' and banco8_bien(m) and not m.sd.escrituras, f'{nombre}: RESET: a la BIOS, sin escribir en la SD')

print(f'\n{len(fallos)} fallos' if fallos else '\nTODO BIEN')
sys.exit(1 if fallos else 0)
