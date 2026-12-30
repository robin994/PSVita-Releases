# Zatch Bell! Mamodo Fury for PS Vita

[Open beta v0.1.0-beta.1](https://github.com/robin994/PSVita-Releases/releases/tag/ports/zatch-bell-mamodo-fury/v0.1.0-beta.1) · [All ports](../README.md#game-ports)

This is a public test. The VPK contains no files from the game discs: you need your own PlayStation 2 discs as `.iso` files.

This port is not made by or supported by the developers or publishers of the game.

## Which version of the game

| Disc | Needed | For |
| --- | --- | --- |
| **Konjiki no Gashbell!! Gekitou! Saikyou no Mamono-tachi**, Japan, **SLPS-25440** | **Yes** | The game itself |
| **Zatch Bell! Mamodo Fury**, USA, **SLUS-21363** | Optional | English text and voices |

The USA disc alone does not work.

## Requirements

- PS Vita or PlayStation TV with HENkaku/taiHEN and VitaShell, and about 1.6 GB free on `ux0:`.
- HENkaku Settings > **Enable Unsafe Homebrew**.
- `libshacccg.suprx` in `ur0:data/` (get it with [ShaRKBR33D](https://github.com/Rinnegatamante/ShaRKBR33D)). If other Vita ports already work for you, you probably have it.
- Strongly recommended: the [CapUnlocker](https://gamebrew.org/wiki/CapUnlocker_Vita) plugin, which lets the game use the fourth CPU core. Copy `CapUnlocker.skprx` to `ur0:tai/`, add the line `ur0:tai/CapUnlocker.skprx` under `*KERNEL` in `ur0:tai/config.txt` and restart the console.
- For English: a computer with Python 3. Nothing else to install.

## Install

1. For English, extract [zatch-bell-mamodo-fury-setup-tools-v0.1.0-beta.1.zip](https://github.com/robin994/PSVita-Releases/releases/download/ports/zatch-bell-mamodo-fury/v0.1.0-beta.1/zatch-bell-mamodo-fury-setup-tools-v0.1.0-beta.1.zip), open a terminal in its folder and run (on Windows use `py` in place of `python3`):

   ```sh
   python3 english.py "path/to/JAPAN.iso" "path/to/USA.iso"
   ```

   It creates `zatch-english.dat` (about 280 MB). The script was tested on macOS only.
2. On the Vita create `ux0:data/zatch/` and copy the **Japanese** `.iso` there, with any name, plus `zatch-english.dat`.
3. Install [zatch-bell-mamodo-fury-v0.1.0-beta.1.vpk](https://github.com/robin994/PSVita-Releases/releases/download/ports/zatch-bell-mamodo-fury/v0.1.0-beta.1/zatch-bell-mamodo-fury-v0.1.0-beta.1.vpk) with VitaShell. The title ID is `GASHV0001`.
4. Launch the game. If something is missing, a message on the screen says what.

## Controls

The Vita buttons match the PlayStation 2 ones. **Circle confirms**, as on the Japanese disc. L and R act as L1 and R1. The left half of the rear touchpad acts as L2, the right half as R2.

**SELECT + START** opens the EXTRA panel: text and voices, English or Japanese, separately. The change applies to what loads next.

Saves are in `ux0:data/zatch/save/`.

## Two players on PlayStation TV

Pair two controllers, then choose **Vs. Mode > 2 Player**. The first controller is player 1, the second is player 2, in split screen. On controllers with them, L2 and R2 work as on the PlayStation 2.

This was tested on a computer with two simulated controllers, **not yet on a real PlayStation TV**.

## Known limits

- Fights show about 56 images per second on average. It drops when two cut-in pictures are on screen together and in big explosions. The game speed does not change. Split screen was never measured.
- The story was checked level by level with automated play, not in one full playthrough. **Levels 15 and 26 were never won in normal play.** Keep more than one save.
- The widescreen fight gauges and two-player support are new in this build and were checked on a computer, not on a console.
- Arcade, minigames and gallery are untested.
- Menus and story scenes stay in 4:3.
- In the memory card question the highlight on "Yes" is a bit short.

## Reports

What helps most: play the story in order, close the game, open it again and choose Continue. Is it the right level? Can you win levels 15 and 26? Easy ends at level 18, Normal at 36, Hard at 40.

After a crash or a freeze, **before launching the game again**, copy `log.txt` and, if present, `errore.txt` from `ux0:data/zatch/`. If you already launched it once, the previous log is `log-prima.txt`. [Open an issue](https://github.com/robin994/PSVita-Releases/issues) with those files, your Vita model, whether CapUnlocker is installed, the level and mode, the language settings and what you were doing.

- Error `C0-13006-0`: turn on **Enable Unsafe Homebrew**.
- Slow game: check that CapUnlocker is listed under `*KERNEL` in `ur0:tai/config.txt`, then restart the console.
- Frame rate reports from the Vita3K emulator are not useful: its speed does not match a real console.
