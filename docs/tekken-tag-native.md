# Tekken Tag Native for PS Vita

[Stable release 1.0.1](https://github.com/robin994/PSVita-Releases/releases/tag/ports/tekken-tag-native/v1.0.1) · [All ports](../README.md#game-ports)

Use your own PlayStation 2 disc of **Tekken Tag Tournament, USA v2.00 (SLUS-20001)**. The expected `SLUS_200.01` is 2,873,728 bytes with SHA-1 `c7ad9a022bdc836827a0cc093f91b4281836f2bb`. The VPK contains no disc image, disc files or saves.

Use a homebrew-enabled PS Vita with VitaShell, unsafe homebrew enabled, and `libshacccg.suprx` in `ur0:data/`. Allow space on `ux0:` for the VPK, your disc image or converted archive and saves. Install the [CapUnlocker](https://gamebrew.org/wiki/CapUnlocker_Vita) plugin to reach 60 FPS: it lets the port use the fourth CPU core. Copy `CapUnlocker.skprx` to `ur0:tai/`, add the line `ur0:tai/CapUnlocker.skprx` under `*KERNEL` in `ur0:tai/config.txt` and restart the console. Without it the game runs at about 33 FPS in detailed stages, and a notice says so at startup.

## Upgrading from 1.0.0 or a release candidate

Back up your saves before installing v1.0.1 (version `01.01`) over an earlier release. You can keep your existing disc image or `tekken.psarc` without converting it again.

## Install

1. Install [tekken-tag-native-v1.0.1.vpk](https://github.com/robin994/PSVita-Releases/releases/download/ports/tekken-tag-native/v1.0.1/tekken-tag-native-v1.0.1.vpk) with VitaShell. It uses title ID `TTTNATV01` and keeps the existing data directory.
2. If an earlier test build left a `runtime.env` under `ux0:data/tekken-tag-native/`, rename it to `runtime.env.bak` for normal play. The game reads any active profile at launch.
3. Choose one data layout below. A leftover `tekken.psarc` takes priority over an image.
4. Launch from LiveArea and allow the disc check to finish. It may take a few minutes on first launch or after you replace the data.

### With movies

Extract [tekken-psarc-tool-v1.0.1.zip](https://github.com/robin994/PSVita-Releases/releases/download/ports/tekken-tag-native/v1.0.1/tekken-psarc-tool-v1.0.1.zip) on your computer. Keep its folder structure intact. Use Python 3 and the FFmpeg tools (ffmpeg with libx264 and ffprobe) on your PATH. From the directory containing the extracted folder, run

```sh
python3 tekken-psarc-tool/port/tools/vita_psarc.py "game.iso" out
```

On Windows you can use `py` in place of `python3`. Replace `game.iso` with your own image or CUE file. Copy the resulting archive intact to `ux0:data/tekken-tag-native/tekken.psarc`.

### Without movies

Copy one ISO or a BIN/CUE pair into `ux0:data/tekken-tag-native/`. Preserve filenames referenced by the CUE. Alternatively, place the extracted disc tree under `ux0:data/tekken-tag-native/iso/`, including `SLUS_200.01`, `TEKKEN.BIN`, `SYSTEM.CNF` and `IRX/`.

## Options → Extra

The VPK includes the HD UI Pack and the animated PS2 boot screen with sound. Both are enabled by default. No separate pack installation is required.

- **HD UI Pack** switches between the widescreen interface and the original menus. The HD pack includes the character selection art, portraits and pre-fight backgrounds.
- **PS2 Boot Screen** toggles the animation and its audio on the next launch.
- **Frame Rate** selects NTSC (59.94 Hz, default) or PAL (50 Hz). PAL slows US game logic and the match timer. Audio stays at 48 kHz. A 60 Hz screen repeats some frames at 50 Hz. Performance varies by scene.

The port saves these options separately from the PS2 memory card. Use Left, Right or Confirm to change a setting. The game still requires your own PS2 disc data.

## Controls and reports

L and R act as L1 and R1. The upper rear-touch corners act as L2 and R2, the lower corners as L3 and R3. Use START to pause and resume.

For local VS Battle on PlayStation TV, pair two DualShock 3 or 4 controllers assigned to ports 1 and 2. Join with START on the second pad. The port checks for two connected pads before enabling VS Battle. Testing used simulated ports on a handheld Vita. Physical PS TV testing is still pending.

For bug reports, include the mode, stage, both teams, and steps to reproduce. Before launching again, copy any relevant `runtime.log`, `runtime-stderr.log`, `error.log`, `gpu.log`, `progress.log` or `movie.log` files from the data directory. Review logs before sharing them.
