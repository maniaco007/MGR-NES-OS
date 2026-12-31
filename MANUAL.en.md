# MGR NES OS manual

**[Português](MANUAL.md)** · [Back to README](README.en.md)

## 1. Before you start

1. **Copy the whole SD card to your PC**, above all the `EDFC` folder (the cartridge's system) and your saves. That copy is what lets you go back to the original system.
2. Have your ROMs (`.nes` and `.fds`, loose or in `.zip`) in a folder on your PC, or already on the card. The app **does not include ROMs**.
3. The card must be **FAT16 or FAT32, with an allocation unit (cluster) of 32 KB or more**. With less, the cartridge gives **error 58** when opening a battery game after the first save. Windows usually formats 8 to 16 GB cards as FAT32 with 8 KB: when formatting (right-click the drive > **Format**), choose **32 kilobytes** under "Allocation unit size". **Formatting erases the card: copy everything to the PC first.** The write plan warns when the card has less than 32 KB.
4. **Check which cartridge you have** in **START > System Info** (Device Info in the factory menu). With **CPLD 2**, the card is set up by the Manager alone. With **CPLD 1**, the factory Disk System freezes: when writing, also choose your own Disk System BIOS (`DISKSYS.ROM`, 8 KB) in **Write to the card** (section 4). Photos and table in the [README](README.en.md#which-cartridge-you-have).


## 2. The Manager

Open `MGR-NES-OS-Gerenciador.exe`. On the left: **NES**, **Disk System**, **System** and **Write to the card**. On opening, the app checks whether a new version is out and shows a notice in the left bar (turn it off in **Help > Check when the program starts**). Click the notice or **Help > Check for updates…** to see what is new and **Download and update**: the app downloads the new `.exe`, checks its SHA-256, swaps the file and reopens (the previous one stays alongside as `.exe.anterior`). **Help > Manual** opens this manual.

### Putting games from your PC on the card

1. On the **NES** page (and then on **Disk System**), **Browse…** to the ROM folder and click **Read folder and prepare** (or **Add ROMs…**). The app identifies the games and downloads the title screen and the cheats.
2. Review the list. On the right, for the selected game: the preview of the cover with the info card, as they will show on the console, **Name on the card**, **Cover** (upload, paste, choose another, remove), **Cheats** (upload, search, view) and **Add / remove from the card**.
3. **Options ▸** sets the name on the card, the preferred region, the console's folders, whether covers and cheats are downloaded when reading the folder and whether existing ones are downloaded again.

### Game folders

In **Options ▸**, **This console's folders** chooses how the games sit inside `Nes` and `Famicom Disk System`: **Console folder only**, **Console and letter**, **Console and region** or **Console, region and letter**.

- **Same subfolders as on the computer**: keeps your own organisation. The subfolders of the folder you picked in **Browse…** go to the root of the card with their games (`Translated\RPG` on the PC becomes `Translated\RPG` on the card). A ROM loose in the picked folder goes to `Nes` or `Famicom Disk System`. If your NES and Disk System folders are together on the PC, pick the same folder on both pages and choose this option on both. Accents are removed from folder names, and a folder called `Favoritos` or `Recentes` gets `(PC)` added, because the menu uses those names for its own lists. Games already on the card do not move. Only `Nes` and `Famicom Disk System` get a folder picture.

- **Also organise the games already on the card (they change folder)**: unticked, the card's games stay where they are. Ticked, they go to `Nes` and `Famicom Disk System` the chosen way. Each move shows in the plan before writing. A game with the same name as another at the destination stays where it is, and only folders left empty are removed.
- **Folders to keep…** lists the card's folders. A ticked folder goes whole into the console folder, without splitting its games (for example, `Disk System\Hacks` becomes `Famicom Disk System\Hacks`).
- A file that is not a ROM (a `.sav` next to the game, for example) is not moved. Moving a game to another folder may drop it from the console's Favorites and Recent: add it again.

### Game info card and cheat names

- The info card is written with the cover, in the app's language: publisher, genre, year, size, mapper, players, battery and cheats.
- **General info…** chooses which data shows for every game. **Game info…** makes an exception for the selected game only, and **Use general info** undoes it.
- To rename a cheat, open the game's cheat list and **right-click** the item. The name has no accents and up to 22 letters.

![NES page](imagens/app-nes.png)

### A card that already has games

**Read games from the card** reads the card's folders, without touching the files, and fills in the missing covers and cheats. A cover already on the card shows in the preview.

### New or formatted card

On an empty card, tick **Install or update the MGR NES OS system** and write: the app creates the complete `EDFC` folder, with `MAPROUT.BIN` and the cartridge cores (`EDFC\MAPS`), which are only written when missing, and the `Favoritos`, `Recentes` and `EDFC\SAVE` folders. The old card's saves are the files in `EDFC\SAVE` of your copy: copy them back to the same place.

### Writing

1. In **Write to the card**, choose the card and tick what you want:
   - **Install or update the MGR NES OS system**
   - **Write the game covers and info cards**
   - **Covers for the 9 menu themes** (unticked, only the MGR theme gets covers: much faster)
   - **Console folder covers**
   - **Write the per-game cheats**
   - **Redo covers, info and cheats already on the card**
   - **Hide the EDFC folder in the game list**
   - **Disk System BIOS** (CPLD 1 cartridges only): **Choose…** your own 8 KB `DISKSYS.ROM`, and the program writes it to `EDFC`
2. Click **Prepare plan** just to check, or **Write to the card…**. The plan shows, file by file, what will be created or replaced.
3. Confirm. Anything replaced first goes to a backup on the PC (**File > Open the last backup**). After writing, the app reads everything back and checks it.
4. Use Windows' **Safely remove** before taking the card out.

Rules the app follows: a ROM already on the card is never replaced, deleted or renamed, and only changes folder when **Also organise the games already on the card** is ticked; `FAVS.DAT` and `RECENTS.DAT` are only created when missing; a game's cheat file is only replaced when you change the list in the app (what was switched on in the console stays); `MAPROUT.BIN` and the cartridge cores are only written when missing, with two exceptions that go to the backup first: a 512-byte `MAPROUT.BIN` table (the factory one or the one from versions 1.0.0 and 1.0.1) becomes the 1 KiB one, which includes NES 2.0 mappers above 255, and the table and the OpenFirmware N8 cores written by earlier versions of the app are updated; ROMs are copied in alphabetical order; if the card changes between the plan and the write, nothing is written.

**Ready-made art library:** in **Write to the card**, the **Download art** button (or **Help > Download the ready-made art library**) downloads, only once, an 85 MB file with 5,280 pictures already converted for the 9 themes. With it, covers take seconds. A picture that is not in the library (a cover of your own, for example) is converted on the PC.

> Without the library, the first conversion of a large collection takes time. To get started quickly, write the MGR theme only and tick the 9 themes later.

![Disk System page](imagens/app-fds.png)

## 3. Controls on the console

| Where | Button | Does |
|---|---|---|
| List | Up / Down | moves the selection |
| List | Left / Right | changes page |
| List | B | opens the folder, or the game menu |
| List | A | goes back to the previous folder |
| List | SELECT | game picture full screen |
| List | START | Main Menu |
| Favorites / Recent | B | starts the game |
| Favorites / Recent | SELECT | removes the game from the list |
| Favorites / Recent | A | goes back |

The bar at the bottom of the screen always shows the buttons that work on that screen.

### Game list and Favorites

![Game Menu, cheats screen, full screen picture and Favorites list](imagens/menu-jogo.png)

- **List:** the title screen and the info card appear next to each game. **SELECT** shows the picture full screen (third frame).
- **Favorites** and **Recent** (fourth frame): the list shows the game name scrolling, the picture and the info card. **B** starts the game, **SELECT** removes it from the list and **A** goes back.

### Game Menu (B on a game)

- **Start game:** loads the game.
- **Add favorite:** adds the game to Favorites.
- **Cheats:** only appears when the game has cheats on the card. Opens the cheat list (second frame): **B** switches the selected cheat on or off, **A** goes back. Up to 5 can be on at the same time, and the choice is saved for that game.

### Main Menu (START)

![Main Menu, Options, System Info and About](imagens/menu-principal.png)

The pictures show the menu in Portuguese; in English the items are the same, in the same order.

- **Favorites** and **Recent:** open the lists (they also appear as folders at the top of the list).
- **Options** (second frame). **B** changes the value of the selected row; **A** goes back and saves.
  - **Audio volume:** **HI** or **LO**.
  - **Sort list:** **YES** shows folders and games in alphabetical order; **NO** uses the order they are in on the card.
  - **Reset to menu:** **YES** makes the console's RESET button go back to the menu; **NO** restarts the game.
  - **Theme:** one of the menu's 9 colour themes (see the themes picture in the README, section "The menu").
  - **Save state:** switches save state on (default **NO**).
  - **Save** and **Load:** the save state keys during the game (default **DOWN + START** saves and **UP + START** loads).
  - **Cover:** **YES** shows the title screen next to the list; **NO** shows the names on the whole row and does not look for covers (useful if the list is slow in a large folder).
- **English / Portugues:** switches the menu language. The choice is saved with the Options.
- **System Info** (third frame): versions of the system (OS), the BIOS and the cartridge's CPLD, and the firmware date.
- **Mappers:** the screen below.
- **About** (fourth frame): system name, credit and the list buttons.

### Mappers screen (Supported Mappers)

![Mappers screen, pages 1 and 2](imagens/menu-mappers.png)

Lists the mappers the cartridge runs with the cores on the card (`EDFC\MAPS` and `MAPROUT.BIN`). The total is at the top; when they do not fit on one screen, **LEFT** and **RIGHT** turn the page (**< 1/2 >**). The highlighted numbers are the mappers with save state. NES 2.0 mappers above 255 (for example **268**, **286** and **319**) come at the end. A game whose mapper is not on the list does not run: the menu warns you and goes back to the list.

## 4. Saves and save state

- Battery saves work as in the cartridge's factory system.
- Save state works as in the factory system: switch it on in **Options** and use the configured keys during the game. In games whose mapper has no save state, the screen shows **No save state**.
- **Save state through OpenFirmware N8:** with **Save state** set to **YES**, games on mappers 5, 30, 31, 37, 45, 46, 59, 60, 108, 114, 116, 121, 132, 136 to 139, 141, 143 to 145, 147, 153, 155 to 157, 159, 165, 172, 173, 176, 177, 187, 190, 192, 194, 195, 197, 208, 210, 215, 216, 228, 229, 238, 244, 249 and 250 (Castlevania III is 5) and games above 512 KB on mappers that have save state use the OpenFirmware N8 engine, with the same keys. **UP + SELECT** opens a menu inside the game (save, load, change slot, back to the menu). The states are kept in `EDFC\STATES`. In these games **RESET** always goes back to the menu. `.fds` games also have save state when `EDFC\DISKSYS.ROM` is present.
- **Games above 512 KB, UNIF and NSF/NSFe music:** open them from the list, with **B** and **Start game**. Large games pause for an instant to read from the card: this is normal. The progress of a UNIF game with a battery is only written on **RESET**: press it before switching off. The Manager does not copy `.unf`, `.unif`, `.nsf` and `.nsfe`: put them on the card with Windows.
- **Older mapper 5 saves** (Just Breed, Uncharted Waters and others): in 1.2.0 these games use another core, and it was not tested whether it reads progress saved with an earlier version. Keep a copy of `EDFC\SAVE`.
- **Disk System:** works as in the factory system, with no external BIOS. On some cartridges (the ones showing **CPLD 1** in System Info), an FDS game opens with a grey or scrambled screen and freezes, in the factory menu too. In that case, choose your own Disk System BIOS in **Write to the card** (an 8 KB file; it belongs to Nintendo and does not come with the program) and write: it goes to `EDFC\DISKSYS.ROM`. With it, the menu opens `.fds` files with the OpenFirmware N8 FDS core (`EDFC\FDSOS.BIN` and `EDFC\MAPS\248.RBF`, written by the program): the screen stays black for a few seconds and the game starts. When you press **RESET**, the progress is saved to the `.fds` itself and the cartridge goes back to the menu: always press **RESET** before switching off. The game opens the same way from the list, from **Favorites** and from **Recent**.

## 5. Going back to the original system

The system lives only on the card, in the `EDFC` folder. **Do not delete the `EDFC` folder: your saves are inside it, in `EDFC\SAVE`.** To go back:

1. From the copy you made in section 1, copy into the card's `EDFC` folder only the system files: `OS.BIN`, `MAPROUT.BIN`, the `OVL*.BIN` and the `OVE*.BIN`, replacing the ones there.
2. Do not copy the `EDFC\SAVE` folder over: the one in the copy is older than the saves on the card.
3. The `FDS*.BIN`, `OVLFDS.BIN` and the new cores in `MAPS` can stay: the original system does not use them.

To undo only the last write, use the files in the app's backup (**File > Open the last backup**).

The covers, info cards and cheats left in `EDFC` do not get in the way of the original system.

## 6. Troubleshooting

| Symptom | What to do |
|---|---|
| Game without a picture | the file name must be the official name (No-Intro standard); read the folder again or pick the cover by hand |
| Info card with only size and mapper | the game is not in the app's game data |
| Covers failed to download | check the internet and read the folder again |
| Error 58 when opening a battery game | the card's allocation unit is smaller than 32 KB: copy everything to the PC, format with 32 KB (section 1) and copy it back |
| Game gone from Favorites or Recent | it changed folder when organising: add it again |
| `EDFC/OVL*.BIN` missing on screen | write the card with **Install or update the system** ticked |
| FDS game with a grey or scrambled screen, frozen | put your own FDS BIOS in `EDFC\DISKSYS.ROM` (section 4) |
| Error A5 when opening a large game, UNIF or NSF | `EDFC\FDSOS.BIN` is missing: write the card with **Install or update the system** ticked |
| Windows warns "unknown publisher" | the `.exe` is not signed; check the release's SHA-256 |

---

**Credits:** The cores for the extra mappers, games above 512 KB, UNIF, NSF/NSFe, save state on those cores and FDS on cartridges with CPLD 1 come from [OpenFirmware N8](https://github.com/LuiskAycardi/OpenFirmware-EverDrive-N8-ChinaVersion), by **Luis Carlos Aycardi Salgado** ([LuiskAycardi](https://github.com/LuiskAycardi)), GPL-3.0-or-later licence. Details in [LICENCA.md](LICENCA.md).

A [Maniaco Game Room](https://www.maniacogameroom.com.br/) project.
