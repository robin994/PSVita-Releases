# I-Ninja for PS Vita

[Open beta v0.1.0-beta.1](https://github.com/robin994/PSVita-Releases/releases/tag/ports/i-ninja/v0.1.0-beta.1) · [All ports](../README.md#game-ports)

This is a public test. The VPK contains no files from the game disc: you need your own PlayStation 2 disc of **I-Ninja, European version (SCES-52099)**, as an `.iso` file. The US and Japanese versions will not work.

This port is not made by or supported by the developers or publishers of the game.

## Requirements

- PS Vita with HENkaku/taiHEN and VitaShell, and about 2.5 GB free on `ux0:`.
- HENkaku Settings > **Enable Unsafe Homebrew**.
- `libshacccg.suprx` in `ur0:data/` (get it with [ShaRKBR33D](https://github.com/Rinnegatamante/ShaRKBR33D)). If other Vita ports already work for you, you probably have it.
- Recommended: the [CapUnlocker](https://gamebrew.org/wiki/CapUnlocker_Vita) plugin, which lets the game use the fourth CPU core. Copy `CapUnlocker.skprx` to `ur0:tai/`, add the line `ur0:tai/CapUnlocker.skprx` under `*KERNEL` in `ur0:tai/config.txt` and restart the console. Without it, busy scenes drop to about 40 FPS.

## Install

1. Install [i-ninja-v0.1.0-beta.1.vpk](https://github.com/robin994/PSVita-Releases/releases/download/ports/i-ninja/v0.1.0-beta.1/i-ninja-v0.1.0-beta.1.vpk) with VitaShell. The title ID is `ININJA001`.
2. Prepare the game files in one of the two ways below.
3. Launch the game.

### With movies

You need a computer with Python 3 and [FFmpeg](https://ffmpeg.org) with libx264. Extract [i-ninja-setup-tools-v0.1.0-beta.1.zip](https://github.com/robin994/PSVita-Releases/releases/download/ports/i-ninja/v0.1.0-beta.1/i-ninja-setup-tools-v0.1.0-beta.1.zip), open a terminal in its folder and run:

```sh
python3 prepare.py "path/to/I-Ninja.iso"
```

On Windows use `py` in place of `python3`. The scripts were tested on macOS only. They check the disc, convert the seven movies (a few minutes) and create the folder `for-vita`. Copy the `data` folder found inside it to the root of the memory card. **Merge it with the existing `data` folder, do not replace that folder.**

To convert the movies only, run `python3 movies.py "path/to/I-Ninja.iso" movies`, then copy the `.mp4` files to `ux0:data/ininja/filmati/`. Keep this exact folder name.

### Without movies

Create `ux0:data/ininja/` and copy your `.iso` there, with any name. Everything works except the movies, which are skipped.

## Controls

The Vita buttons match the PlayStation 2 ones. L and R act as L1 and R1. The left half of the rear touchpad acts as L2, the right half as R2.

## Options

- **Frame Rate**: 30, 50, 60 or no limit. The game speed does not change.
- **Widescreen**: on by default.

Both are saved on the console, apart from your game saves. Saves are in `ux0:data/ininja/save/`.

## Known limits

- Nobody has finished the game on this port yet. Keep more than one save.
- Some levels drop to 40-45 FPS for a few seconds. Small stutters can happen the first time an effect appears.
- One brown object without its texture in a level of the first world.
- PlayStation TV is untested.

## Reports

What helps most: finish the first mission, close the game, open it again and choose "Load Game". Does it resume from the right place?

After a crash or a freeze, **before launching the game again**, copy `log.txt`, `log-prima.txt` and, if present, `errore.txt` from `ux0:data/ininja/`. [Open an issue](https://github.com/robin994/PSVita-Releases/issues) with those files, your Vita model, whether CapUnlocker is installed, the level and what you were doing.

- Error `C0-13006-0`: turn on **Enable Unsafe Homebrew**.
- Slow game: check that CapUnlocker is listed under `*KERNEL` in `ur0:tai/config.txt`, then restart the console.
- Frame rate reports from the Vita3K emulator are not useful: its speed does not match a real console.
