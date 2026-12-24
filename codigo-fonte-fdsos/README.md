# Código-fonte do FDSOS.BIN

**[English below](#source-code-of-fdsosbin)**

`EDFC/FDSOS.BIN` é uma versão **modificada** do OS do [OpenFirmware N8](https://github.com/LuiskAycardi/OpenFirmware-EverDrive-N8-ChinaVersion) **v1.2.0**, de **Luis Carlos Aycardi Salgado** ([LuiskAycardi](https://github.com/LuiskAycardi)). Copyright © 2026 Luis Carlos Aycardi Salgado; modificações © 2026 Maniaco Game Room.

Licença: **GNU GPL, versão 3 ou posterior** (GPL-3.0-or-later), sem nenhuma garantia. Texto completo em [LICENSE](LICENSE).

## O que foi modificado (dezembro de 2026)

- **20/12/2026 (MGR NES OS 1.0.3):** `os/src/cadena.s` (novo) abre direto o `.fds` escolhido no menu MGR, com o núcleo `EDFC/MAPS/248.RBF`, e no RESET volta ao menu. Ajustes para isso em `arranque.s`, `fat.s`, `fds_ovl.s`, `lanzar.s`, `os.inc`, `overlay.s`, `principal.s` e no `Makefile`. `banco.s` ficou de fora (`banco.s.sin-uso`). Teste novo: `os/herramientas/probar_cadena.py`.
- **22/12/2026 (MGR NES OS 1.1.0):** `cadena.s`, `lanzar.s` e `overlay.s` guardam e devolvem as opções do menu ao abrir um jogo de Disk System e ao sair dele.

Esta pasta traz as partes `os/`, `tools/bios` e `tools/fds` do OpenFirmware N8. O projeto completo está no repositório dele.

## Compilar

Linux ou WSL, com `make`, Python 3 e [cc65](https://cc65.github.io/):

```
make -C os
```

`os/build/OS.BIN` é o `FDSOS.BIN`. Para a versão da 1.0.3, aplique antes `patch -p1 < versao-1.0.3.patch`.

| MGR NES OS | SHA-1 do `FDSOS.BIN` |
|---|---|
| 1.1.0 | `5c56a7d16fc29165e18e114ed2b53c809e91dc9d` |
| 1.0.3 | `5657df26948396a6caf6c36e787d543ed3359e41` |

---

# Source code of FDSOS.BIN

`EDFC/FDSOS.BIN` is a **modified** version of the OS from [OpenFirmware N8](https://github.com/LuiskAycardi/OpenFirmware-EverDrive-N8-ChinaVersion) **v1.2.0**, by **Luis Carlos Aycardi Salgado** ([LuiskAycardi](https://github.com/LuiskAycardi)). Copyright © 2026 Luis Carlos Aycardi Salgado; modifications © 2026 Maniaco Game Room.

Licence: **GNU GPL, version 3 or later** (GPL-3.0-or-later), without any warranty. Full text in [LICENSE](LICENSE).

## What was modified (December 2026)

- **2026-12-20 (MGR NES OS 1.0.3):** `os/src/cadena.s` (new) directly starts the `.fds` picked in the MGR menu, with the `EDFC/MAPS/248.RBF` core, and goes back to the menu on RESET. Adjustments for it in `arranque.s`, `fat.s`, `fds_ovl.s`, `lanzar.s`, `os.inc`, `overlay.s`, `principal.s` and the `Makefile`. `banco.s` was left out (`banco.s.sin-uso`). New test: `os/herramientas/probar_cadena.py`.
- **2026-12-22 (MGR NES OS 1.1.0):** `cadena.s`, `lanzar.s` and `overlay.s` save and restore the menu options when a Disk System game starts and when you leave it.

This folder holds the `os/`, `tools/bios` and `tools/fds` parts of OpenFirmware N8. The complete project is in its own repository.

## Building

Linux or WSL, with `make`, Python 3 and [cc65](https://cc65.github.io/):

```
make -C os
```

`os/build/OS.BIN` is `FDSOS.BIN`. For the 1.0.3 version, first apply `patch -p1 < versao-1.0.3.patch`. The SHA-1 of each version is in the table above.

A [Maniaco Game Room](https://www.maniacogameroom.com.br/) project.
