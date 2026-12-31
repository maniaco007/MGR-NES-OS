![MGR NES OS · Maniaco Game Room](imagens/banner.webp)

# MGR NES OS

**[Português](README.md)**

A custom menu for the **EverDrive N8 clone** (NES / Famicom), in Portuguese and English, with each game's picture next to the list, per-game cheats, favourites, recent games and 9 themes, plus **MGR NES OS · Manager**, a Windows app that prepares the SD card.

A [Maniaco Game Room](https://www.maniacogameroom.com.br/) project.

> **Read first:** tested on **two** EverDrive N8 clones: one with **CPLD 2** (board **V3.0 2024.1**) and one with **CPLD 1** (see [Which cartridge you have](#which-cartridge-you-have)). Other boards, including Krikzz's original EverDrive N8, were not tested and may not boot with this system. The system lives on the **SD card** (`EDFC` folder); nothing is written to the cartridge's memory: to go back, just copy the old system files back (see the [manual](MANUAL.en.md)), without deleting the `EDFC` folder, which holds your saves. **Back up the card first.**

![Console folder, list with picture and info card, and Main Menu in Portuguese and in English](imagens/menu-idiomas.png)

## The menu

- Boots straight into the game list, with folders organised however you like.
- **Game title screen** next to the list and a **game info card** (publisher, genre, year, size, mapper, players, battery and cheats). **SELECT** shows the picture full screen.
- **Per-game Game Genie cheats:** in the game menu you switch each one on or off (up to 5 at the same time).
- **Favourites** and **Recent** (32 each), pinned at the top of the list.
- **9 colour themes**, chosen in Options.
- **Portuguese or English**, chosen in the Main Menu.
- **Save state** as in the factory system and also in games it does not cover, such as **Castlevania III** (mapper 5), on 48 more mappers.
- **Games above 512 KB**, **UNIF** files (`.unf`, `.unif`) and **NSF/NSFe** music.
- **Famicom Disk System** as in the factory system (no external BIOS needed).
- **FDS on cartridges with CPLD 1** (see System Info), where the factory FDS freezes on a grey screen: with your own FDS BIOS in `EDFC\DISKSYS.ROM`, the menu opens `.fds` files with the FDS core from [OpenFirmware N8](https://github.com/LuiskAycardi/OpenFirmware-EverDrive-N8-ChinaVersion), by LuiskAycardi.
- **Cover: YES / NO** in Options: with NO, the list uses the whole row and does not look for covers.
- Folders with more than 254 games open as one continuous list.
- **NES 2.0 games with mappers above 255** (for example Quest Forge, mapper 268) run when there is a core for them; without a core, the menu warns you and goes back to the list.
- Own picture for the `Nes` and `Famicom Disk System` folders; the `EDFC` folder is hidden.
- MGR **boot screen** when the cartridge starts, before the list.

![Game picture and info card in the 9 themes](imagens/menu-temas.png)

## The app: MGR NES OS · Manager

![App, NES page](imagens/app-nes.png)

One page for **NES** and one for **Disk System**. With it you:

1. pick the **ROM folder on your PC** (or single files, `.zip` included), or read the **games already on the card**;
2. identify each game against the No-Intro database;
3. **download the title screen and the cheats** and convert them to the console's format, on your PC;
4. review the list: picture preview with the info card, **upload, paste or choose another** cover, search, upload, view or rename cheats, choose the info card data, change the name on the card, add or remove games;
5. choose **each console's folders** (console only, by letter, by region, both, or **the same subfolders as on the computer**) and, if you want, organise the games already on the card the same way, keeping whole the folders you tick;
6. see the **plan file by file**; nothing is written until you say "yes". **A ROM already on the card is never replaced, deleted or renamed**, and only changes folder if you ask to organise; anything replaced first goes to a backup on the PC;
7. install the system (`EDFC` folder), the pictures in the 9 themes and the folder pictures, also on a new or formatted card.

![App, Disk System page](imagens/app-fds.png)

Portuguese or English, colour themes for the app and in-app updates checked by SHA-256 (**Help > Check for updates…**).

## How to use

1. Download **`MGR-NES-OS-Gerenciador.exe`** from **[Releases](../../releases)** (a single file, no install).
2. **Copy the whole SD card to your PC** (above all the `EDFC` and save folders).
3. Open the app, pick the ROM folder in **NES** and in **Disk System** and click **Read folder and prepare** (or **Read games from the card**).
4. In **Write to the card**, choose the card, review the plan and write.
5. Put the card in the cartridge and switch the console on.

Step by step, controls and how to go back to the original system: **[Manual](MANUAL.en.md)**.

## Requirements

- EverDrive N8 clone with CPLD 2 or CPLD 1 (see [Which cartridge you have](#which-cartridge-you-have)), with the card that already works in it.
- Windows 10 or 11 and internet.
- SD card in **FAT16 or FAT32, with an allocation unit of 32 KB or more**. With less, the cartridge gives error 58 when opening a battery game after the first save (the [manual](MANUAL.en.md) shows how to format).

## Which cartridge you have

Some EverDrive N8 clones look the same outside and differ inside. What tells the two tested ones apart is the **CPLD** number, shown in **START > System Info**.

| | Cartridge with **CPLD 2** (board V3.0 2024.1) | Cartridge with **CPLD 1** |
|---|---|---|
| Disk System on the factory system | works | grey or scrambled screen, freezes |
| How to set up the card | write with the Manager | write with the Manager and, in **Write to the card**, choose your own Disk System BIOS (`DISKSYS.ROM`, 8 KB) |

Everything else is the same on both: same program, same system, same options. With CPLD 2, do not choose the BIOS: the factory Disk System already works, and the other path was not tested on that cartridge. The BIOS belongs to Nintendo and does not come with the program.

| Cartridge with CPLD 2 | Cartridge with CPLD 1 (EverGenesis-N8 / N8-Plus) | System Info of the CPLD 1 cartridge |
|---|---|---|
| ![EverDrive N8 clone with CPLD 2, board V3.0 2024.1](imagens/cartucho-cpld2.webp) | ![EverGenesis-N8 (N8-Plus) clone with CPLD 1](imagens/cartucho-cpld1.webp) | ![System Info: OS 13, Bios 5, CPLD 1](imagens/info-sistema-cpld1.webp) |

## Known limits

- Version **1.2.0**, the sixth published one.
- Games above 512 KB pause for an instant to read from the card. The ones on mappers 163 and 227 do not open.
- UNIF and NSF/NSFe were only tested in simulation. The Manager does not copy these files: put them on the card with Windows.
- Mapper 5 games moved to an open core, which does not have the factory cheats.
- With the **ready-made art library** (**Download art** button, 85 MB, only once), the covers for the 9 themes take seconds. Only a picture that is not in the library is converted on the PC.
- Cheats only for NES games (Game Genie, up to 15 per game in the list, 5 on at the same time).
- The app has no theme editor yet.
- The info card depends on the game being in the app's game data; without data it shows only size and mapper.

## Credits

**[OpenFirmware N8](https://github.com/LuiskAycardi/OpenFirmware-EverDrive-N8-ChinaVersion)**, by **Luis Carlos Aycardi Salgado** ([LuiskAycardi](https://github.com/LuiskAycardi)): free firmware for the EverDrive N8, under **GPL-3.0-or-later**. These parts of MGR NES OS come from it:

- the cores for the extra mappers and the large games (`100` to `109`, `111` to `117`, `119`, `121`, `122`, `124` and `218.RBF`) and their routes in `MAPROUT.BIN` and `FDSROUT.BIN`;
- the Disk System core for cartridges with CPLD 1 (`248.RBF`);
- `FDSOS.BIN` and the `FDSOSX`, `FDSLANG` and `FDSNSF.BIN` files, a modified version of its OS. The source is in [codigo-fonte-fdsos](codigo-fonte-fdsos/).

These files follow the GPL, not the MGR NES OS licence. Versions and source code of each one: [LICENCA.md](LICENCA.md#openfirmware-n8-components-gpl-30-or-later).

Licence: [LICENCA.md](LICENCA.md). No ROMs. Independent project, not affiliated with Nintendo or Krikzz.
