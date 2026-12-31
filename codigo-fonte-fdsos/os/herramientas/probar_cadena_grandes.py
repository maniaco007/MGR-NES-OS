#!/usr/bin/env python3
"""probar_cadena_grandes.py — probar_ss_grandes.py en el modo cadena del menu MGR (src/cadena.s): mismos argumentos.

Cambia de aquel solo cómo se arranca y se lanza (cad_modo, cad_clus y cad_tam, como el módulo del menu MGR, en vez del menú de
este OS) y lo que pasa al RESET (la BIOS), y añade que el registro del último juego y las opciones del menu MGR sigan enteros en
el banco 8 durante el juego, después de todas las paradas."""
import pathlib
AQUI = pathlib.Path(__file__).resolve().parent
f = (AQUI / 'probar_ss_grandes.py').read_text(encoding='utf-8')


def cambia(a, b, n=1):
    global f
    assert f.count(a) == n, (f.count(a), a)
    f = f.replace(a, b)


cambia("for n in ('OS.BIN', 'OSX.BIN', 'LANG.BIN'):\n    shutil.copy(pathlib.Path(a.os).parent / n, t / 'edfc' / n)",
       "shutil.copy(a.os, t / 'edfc/OS.BIN')\n"
       "ET = {x.split()[2][1:]: int(x.split()[1], 16) & 0x7FFF | 0x18000 for x in (pathlib.Path(a.os).parent / 'os.lbl').read_text().splitlines()}\n"
       "PROPIOS = {f'EDFC/{d}': (pathlib.Path(a.os).parent / o).read_bytes() for o, d in\n"
       "           (('OS.BIN', 'FDSOS.BIN'), ('OSX.BIN', 'FDSOSX.BIN'), ('LANG.BIN', 'FDSLANG.BIN'))}\n"
       "PROPIOS['EDFC/FDSROUT.BIN'] = bytes([0xFF]) * 1024")
cambia("[(f'EDFC/MAPS/{r}.RBF', b'RBF%d' % r + bytes(2048)) for r in rbfs]",
       "list(PROPIOS.items()) + [(f'EDFC/MAPS/{218 if r == 118 else r}.RBF', b'RBF%d' % r + bytes(2048)) for r in rbfs]")
i, j = f.index('def arrancar('), f.index('def fotogramas(')
f = f[:i] + '''def cadena(m, ss=1):
    """La BIOS ya saltó a $8000: lo que deja el módulo del menu MGR."""
    x = subprocess.run(['mshowfat', '-i', f'{t}/g.img@@{8192 * 512}', '::GRANDE.NES'], check=True, capture_output=True, text=True).stdout
    c = int(x.split('<')[1].split('-')[0].rstrip('>\\n'))
    m.prgram[ET['cad_modo']] = 1
    m.prgram[ET['cad_clus']:ET['cad_clus'] + 4] = c.to_bytes(4, 'little')
    m.prgram[ET['cad_tam']:ET['cad_tam'] + 4] = bytes(4)           # el menu MGR no da el tamaño de un .nes
    reg = bytearray(b'\\x77' * 0x10B)
    reg[10:21] = b'GRANDE.NES\\0'
    m.banco8 = bytes(reg) + bytes.fromhex('55aa00ff') + bytes(range(1, 75)) + bytes([0, 1, 1, 0, 4, ss, 0x14, 0x18]) + bytes.fromhex('55aa00ff')
    m.prgram[0x11A40:0x11A40 + len(m.banco8)] = m.banco8
    m.prgram[0:0x8000] = BATERIA                  # la partida que cargó el menu MGR (bancos 0-3): la guarda él al volver


BATERIA = bytes((i * 7 + (i >> 8)) & 0xFF for i in range(0x8000))


def banco8_bien(m):
    return bytes(m.prgram[0x11A40:0x11A40 + len(m.banco8)]) == m.banco8


def bateria_bien(m):
    # (en $6000 y $6001 escribe el propio juego de prueba)
    d = [i for i in range(2, 0x8000) if m.prgram[i] != BATERIA[i]]
    if d:
        print('   PRG-RAM distinta:', len(d), 'bytes,', hex(d[0]), '-', hex(d[-1]))
    return not d


def arrancar(img, ss=1):
    m = Parada(bios, SD(img.read_bytes(), sdhc=True))
    assert m.arrancar_bios() == 'parada'
    cadena(m, ss)
    return m


def lanzar(m):
    r = m.correr(60_000_000, solo_es(lambda m: m.mapper != 0xFF), nmi_cada=9000)
    return r == 'parada' and banco8_bien(m) and bateria_bien(m)


def reinicio(m):
    """RESET: vuelve a la BIOS, que carga otra vez el OS.BIN y salta a $8000."""
    m.reset_consola()
    ok = m.correr(80_000_000, lambda m: not m.bios_off() and m.cpu.pc >= 0xC000, nmi_cada=9000) == 'parada' and banco8_bien(m)
    m.mapper = 0xFF
    ok = ok and m.correr(4_000_000, lambda m: m.bios_off() and m.cpu.pc == 0x8000) == 'parada'
    cadena(m)
    return ok


''' + f[j:]
cambia("        m.reset_consola()\n        m.correr(4_000_000, nmi_cada=9000)\n        lanzar(m)\n", "        reinicio(m)\n        lanzar(m)\n")
cambia("    m.reset_consola()\n    m.correr(4_000_000, nmi_cada=9000)\n    comprobar(m.mapper == 0xFF and 'GRANDE' in m.pantalla(), f'{mp}: RESET, el menú')\n",
       "    comprobar(reinicio(m), f'{mp}: RESET: la BIOS y el menu MGR')\n")
cambia("    # RESET y otro lanzamiento: el archivo vale\n",
       "    comprobar(bateria_bien(m) or mp in ('5', '176'), f'{mp}: la partida (PRG-RAM), intacta')      # (en el 5 y el 176 la cambia la propia prueba)\n    comprobar(banco8_bien(m), f'{mp}: registro y opciones del menu MGR enteros tras {len(m.paradas)} paradas')\n    # RESET y otro lanzamiento: el archivo vale\n")
cambia("    comprobar(bytes(m.prgram[0x8100:0xA000]) == bytes(m.prgram[0x10100:0x12000]), f'{mp}: el banco 8, copiado al 4')\n",
       "    dif = [i + 0x6000 for i in range(0x100, 0x2000) if m.prgram[0x8000 + i] != m.prgram[0x10000 + i]]\n"
       "    comprobar(all(0x7A40 <= i < 0x7BA5 for i in dif), f'{mp}: el banco 8, copiado al 4, salvo el registro y las opciones ({[hex(i) for i in dif[:3] + dif[-3:]]})')\n")
# (con $13 = $14 = 0, `asentar` da por asentado el juego antes de traer sus primeros bancos, y la tecla se pierde en la parada)
cambia("comprobar(lanzar(m) and asentar(m) and pulsar(m, 0x18), f'{mp}: otra vez y cargar')",
       "comprobar(lanzar(m) and all(asentar(m) and fotogramas(m, 2) is None for _ in range(10)) and asentar(m) and pulsar(m, 0x18), f'{mp}: otra vez y cargar')")
cambia("comprobar(len(m.paradas) >= 3 and", "comprobar(banco8_bien(m) and len(m.paradas) >= 3 and")
f = f.replace('__file__', repr(str(AQUI / 'probar_ss_grandes.py')))
exec(compile(f, 'probar_cadena_grandes', 'exec'))
