# MGR NES OS manual

**[Português](MANUAL.md)** · [Back to README](README.en.md)

## 1. Before you start

1. **Copy the whole SD card to your PC**, above all the `EDFC` folder (the cartridge's system) and your saves. That copy is what lets you go back to the original system.
2. Have your ROMs (`.nes` and `.fds`, loose or in `.zip`) in a folder on your PC, or already on the card. The app **does not include ROMs**.
3. The card must be **FAT16 or FAT32, with an allocation unit (cluster) of 32 KB or more**. With less, the cartridge gives **error 58** when opening a battery game after the first save. Windows usually formats 8 to 16 GB cards as FAT32 with 8 KB: when formatting (right-click the drive > **Format**), choose **32 kilobytes** under "Allocation unit size". **Formatting erases the card: copy everything to the PC first.** The write plan warns when the card has less than 32 KB.


## 2. The Manager

Open `MGR-NES-OS-Gerenciador.exe`. On the left: **NES**, **Disk System**, **System** and **Write to the card**. On opening, the app checks whether a new version is out and shows a notice in the left bar (turn it off in **Help > Check when the program starts**). Click the notice or **Help > Check for updates…** to see what is new and **Download and update**: the app downloads the new `.exe`, checks its SHA-256, swaps the file and reopens (the previous one stays alongside as `.exe.anterior`). **Help > Manual** opens this manual.

### Putting games from your PC on the card

1. On the **NES** page (and then on **Disk System**), **Browse…** to the ROM folder and click **Read folder and prepare** (or **Add ROMs…**). The app identifies the games and downloads the title screen and the cheats.
2. Review the list. On the right, for the selected game: the preview of the cover with the info card, as they will show on the console, **Name on the card**, **Cover** (upload, paste, choose another, remove), **Cheats** (upload, search, view) and **Add / remove from the card**.
3. **Options ▸** sets the name on the card, the preferred region, the console's folders, whether covers and cheats are downloaded when reading the folder and whether existing ones are downloaded again.

### Game folders

In **Options ▸**, **This console's folders** chooses how the games sit inside `Nes` and `Famicom Disk System`: **Console folder only**, **Console and letter**, **Console and region** or **Console, region and letter**.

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
2. Click **Prepare plan** just to check, or **Write to the card…**. The plan shows, file by file, what will be created or replaced.
3. Confirm. Anything replaced first goes to a backup on the PC (**File > Open the last backup**). After writing, the app reads everything back and checks it.
4. Use Windows' **Safely remove** before taking the card out.

Rules the app follows: a ROM already on the card is never replaced, deleted or renamed, and only changes folder when **Also organise the games already on the card** is ticked; `FAVS.DAT` and `RECENTS.DAT` are only created when missing; a game's cheat file is only replaced when you change the list in the app (what was switched on in the console stays); `MAPROUT.BIN` and the cartridge cores are only written when missing, with two exceptions that go to the backup first: a 512-byte `MAPROUT.BIN` table (the factory one or the one from versions 1.0.0 and 1.0.1) becomes the 1 KiB one, which includes NES 2.0 mappers above 255, and the `104.RBF` written by earlier versions is updated; ROMs are copied in alphabetical order; if the card changes between the plan and the write, nothing is written.

> In a large collection the first conversion takes time: about 1 second per picture and per theme. To get started quickly, write the MGR theme only and tick the 9 themes later.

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

### Game menu

**Start game**, **Add favorite** and **Cheats** (only shown when the game has cheats on the card). On the cheats screen you switch each one on or off; up to 5 can be on at the same time, and the choice is saved for that game.

### Main Menu (START)

- **Favorites** and **Recent**: the lists (they also appear as folders at the top of the list).
- **Options**: audio volume, sort the list, reset goes to the menu, **theme** (9 themes), **save state** (on/off) and the save and load keys (by default **DOWN + START** saves and **UP + START** loads).
- **English / Portugues**: switches the menu language. The choice is saved with the Options.
- **System Info**, **Mappers** (mappers the cartridge supports, including NES 2.0 ones above 255) and **About**.

## 4. Saves and save state

- Battery saves work as in the cartridge's factory system.
- Save state works as in the factory system: switch it on in **Options** and use the configured keys during the game. In games whose mapper has no save state, the screen shows **No save state**.

## 5. Going back to the original system

The system lives only on the card, in the `EDFC` folder. **Do not delete the `EDFC` folder: your saves are inside it, in `EDFC\SAVE`.** To go back:

1. From the copy you made in section 1, copy into the card's `EDFC` folder only the system files: `OS.BIN`, the `OVL*.BIN` and the `OVE*.BIN`, replacing the ones there.
2. Do not copy the `EDFC\SAVE` folder over: the one in the copy is older than the saves on the card.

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
| Windows warns "unknown publisher" | the `.exe` is not signed; check the release's SHA-256 |

---

A [Maniaco Game Room](https://www.maniacogameroom.com.br/) project.
