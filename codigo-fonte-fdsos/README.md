# Código-fonte do FDSOS.BIN

**[English below](#source-code-of-fdsosbin)**

`EDFC/FDSOS.BIN`, `FDSOSX.BIN`, `FDSLANG.BIN` e `FDSNSF.BIN` são uma versão **modificada** do OS do [OpenFirmware N8](https://github.com/LuiskAycardi/OpenFirmware-EverDrive-N8-ChinaVersion) **v1.3.0-beta7**, de **Luis Carlos Aycardi Salgado** ([LuiskAycardi](https://github.com/LuiskAycardi)). Copyright © 2026 Luis Carlos Aycardi Salgado; modificações © 2026 Maniaco Game Room.

Licença: **GNU GPL, versão 3 ou posterior** (GPL-3.0-or-later), sem nenhuma garantia. Texto completo em [LICENSE](LICENSE).

## O que foi modificado

- **20/12/2026 (MGR NES OS 1.0.3):** `os/src/cadena.s` (novo) abre direto o `.fds` escolhido no menu MGR, com o núcleo `EDFC/MAPS/248.RBF`, e no RESET volta ao menu.
- **22/12/2026 (MGR NES OS 1.1.0):** guarda e devolve as opções do menu ao abrir um jogo e ao sair dele.
- **31/12/2026 (MGR NES OS 1.2.0):** passa da v1.2.0 para a v1.3.0-beta7. O menu MGR também abre por aqui jogos acima de 512 KB, UNIF, NSF/NSFe e os jogos com save state dos núcleos abertos, com as teclas e o idioma do menu MGR. Os arquivos têm nomes `FDS*` e os núcleos `254` e `118` do OpenFirmware usam os números `248` e `218`, para não cobrir os de fábrica. A área das opções do menu fica livre no overlay dos save states (`n8os.cfg`).

Arquivos mudados em relação à v1.3.0-beta7, todos em `os/`: `Makefile`, `n8os.cfg`, `nsf/gen_pantalla.py`, `herramientas/comprobar_os.py` e, em `src/`, `fat.s`, `fds_ovl.s`, `gg.s`, `idioma.s`, `lanzar.s`, `mj_ovl.s`, `nsf.s`, `os.inc`, `overlay.s`, `principal.s`, `ss.s` e `ss_prog.s`. Novos: `src/cadena.s`, `herramientas/probar_cadena.py` e `herramientas/probar_cadena_grandes.py`. O modo banco (`banco.s`) não entra na compilação.

Esta pasta traz as partes `os/`, `tools/bios` e `tools/fds` do OpenFirmware N8. O projeto completo está no repositório dele.

## Compilar

Linux ou WSL, com `make`, Python 3 e [cc65](https://cc65.github.io/):

```
make -C os
```

| Arquivo gerado em `os/build` | Nome no cartão (`EDFC`) | SHA-1 na 1.2.0 |
|---|---|---|
| `OS.BIN` | `FDSOS.BIN` | `65fd6a553183aaa5000007fcadd5cdd3187ad2a7` |
| `OSX.BIN` | `FDSOSX.BIN` | `b212912d78cccae18b0872315cf20462af67533b` |
| `LANG.BIN` | `FDSLANG.BIN` | `10fc1799cc16bb5ca490c64dc01c733e9abd47f1` |
| `NSFPLAY.BIN` | `FDSNSF.BIN` | `f6649a99c9aeed417bea5808d0077d5262d815cf` |

`FDSROUT.BIN` é o `MAPROUT.BIN` da v1.3.0-beta7, sem mudança.

A fonte das versões 1.0.3 e 1.1.0 está [nesta mesma pasta, no estado anterior do repositório](https://github.com/maniaco007/MGR-NES-OS/tree/3841e00/codigo-fonte-fdsos).

---

# Source code of FDSOS.BIN

`EDFC/FDSOS.BIN`, `FDSOSX.BIN`, `FDSLANG.BIN` and `FDSNSF.BIN` are a **modified** version of the OS from [OpenFirmware N8](https://github.com/LuiskAycardi/OpenFirmware-EverDrive-N8-ChinaVersion) **v1.3.0-beta7**, by **Luis Carlos Aycardi Salgado** ([LuiskAycardi](https://github.com/LuiskAycardi)). Copyright © 2026 Luis Carlos Aycardi Salgado; modifications © 2026 Maniaco Game Room.

Licence: **GNU GPL, version 3 or later** (GPL-3.0-or-later), without any warranty. Full text in [LICENSE](LICENSE).

## What was modified

- **2026-12-20 (MGR NES OS 1.0.3):** `os/src/cadena.s` (new) directly starts the `.fds` picked in the MGR menu, with the `EDFC/MAPS/248.RBF` core, and goes back to the menu on RESET.
- **2026-12-22 (MGR NES OS 1.1.0):** saves and restores the menu options when a game starts and when you leave it.
- **2026-12-31 (MGR NES OS 1.2.0):** moves from v1.2.0 to v1.3.0-beta7. The MGR menu also uses it to start games above 512 KB, UNIF, NSF/NSFe and the save state games of the open cores, with the keys and language of the MGR menu. The files are named `FDS*`, and OpenFirmware's `254` and `118` cores use the numbers `248` and `218`, so they do not cover the factory ones. The area of the menu options is left free in the save state overlay (`n8os.cfg`).

Files changed from v1.3.0-beta7, all under `os/`: `Makefile`, `n8os.cfg`, `nsf/gen_pantalla.py`, `herramientas/comprobar_os.py` and, in `src/`, `fat.s`, `fds_ovl.s`, `gg.s`, `idioma.s`, `lanzar.s`, `mj_ovl.s`, `nsf.s`, `os.inc`, `overlay.s`, `principal.s`, `ss.s` and `ss_prog.s`. New: `src/cadena.s`, `herramientas/probar_cadena.py` and `herramientas/probar_cadena_grandes.py`. Bank mode (`banco.s`) is left out of the build.

This folder holds the `os/`, `tools/bios` and `tools/fds` parts of OpenFirmware N8. The complete project is in its own repository.

## Building

Linux or WSL, with `make`, Python 3 and [cc65](https://cc65.github.io/):

```
make -C os
```

The files built in `os/build`, their names on the card and their SHA-1 are in the table above. `FDSROUT.BIN` is the `MAPROUT.BIN` from v1.3.0-beta7, unchanged.

The source of versions 1.0.3 and 1.1.0 is in [this same folder, in the earlier state of the repository](https://github.com/maniaco007/MGR-NES-OS/tree/3841e00/codigo-fonte-fdsos).

A [Maniaco Game Room](https://www.maniacogameroom.com.br/) project.
