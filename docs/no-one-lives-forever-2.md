# No One Lives Forever 2: A Spy in H.A.R.M.'s Way for PS Vita

[Open beta v0.1.0-beta.2](https://github.com/robin994/PSVita-Releases/releases/tag/ports/no-one-lives-forever-2/v0.1.0-beta.2) · [All ports](../README.md#game-ports)

This is a public test, single player only. The VPK contains no game data: you need your own copy of **No One Lives Forever 2** for PC, English, updated to **1.3** (the folder contains `Update_v1x3.rez`). Other languages are untested.

This port is not made by or supported by the developers or publishers of the game.

## Requirements

- PS Vita with HENkaku/taiHEN and VitaShell, and about 1.9 GB free on `ux0:`.
- HENkaku Settings > **Enable Unsafe Homebrew**.
- `libshacccg.suprx` in `ur0:data/` (get it with [ShaRKBR33D](https://github.com/Rinnegatamante/ShaRKBR33D)).
- Recommended: the [CapUnlocker](https://gamebrew.org/wiki/CapUnlocker_Vita) plugin, which lets the game use the fourth CPU core. Copy `CapUnlocker.skprx` to `ur0:tai/`, add the line `ur0:tai/CapUnlocker.skprx` under `*KERNEL` in `ur0:tai/config.txt` and restart the console. Without it the game is slower.

## Install

1. Install [no-one-lives-forever-2-v0.1.0-beta.2.vpk](https://github.com/robin994/PSVita-Releases/releases/download/ports/no-one-lives-forever-2/v0.1.0-beta.2/no-one-lives-forever-2-v0.1.0-beta.2.vpk) with VitaShell. The title ID is `NOLF20000`.
2. Create `ux0:data/nolf2/` and copy these files there from your PC installation:

   | File | Size |
   | --- | --- |
   | `GAME.REZ` | 214 MB |
   | `GAME2.REZ` | 1086 MB |
   | `SOUND.REZ` | 344 MB |
   | `Update_v1x3.rez` | 70 MB |
   | `GAMEDLL.REZ` | 6 MB |
   | `Engine.REZ`, `ltmsg.dll`, `autoexec.cfg` | under 1 MB |

3. Inside `ux0:data/nolf2/` create the folders `Profiles`, `Save` and `custom`. Copy `Profiles/Default.prf` from your PC installation to `ux0:data/nolf2/Profiles/`.
4. Launch the game.

If a copy was interrupted, compare the file sizes: an incomplete archive makes the game close at startup.

### Opening logos (optional)

The four opening logos must be converted on a computer with Python 3 and [FFmpeg](https://ffmpeg.org) with libx264. Without them the game skips the logos. The story scenes are not movies and always play.

Extract [no-one-lives-forever-2-movie-tool-v0.1.0-beta.2.zip](https://github.com/robin994/PSVita-Releases/releases/download/ports/no-one-lives-forever-2/v0.1.0-beta.2/no-one-lives-forever-2-movie-tool-v0.1.0-beta.2.zip), open a terminal in its folder and run:

```sh
python3 movies.py "path/to/No One Lives Forever 2/Movies" for-vita
```

On Windows use `py` in place of `python3`. The script was tested on macOS only. Copy the `.mp4` files to `ux0:data/nolf2/Movies/`.

## Controls

| Button | Action |
| --- | --- |
| Left / right stick | Move / look |
| R | Fire |
| L (hold) | Aim: closer view, or the scope if the weapon has one |
| Cross | Jump; confirm in menus; skip a scene |
| Circle | Tap to stay crouched, hold to crouch while held; back in menus |
| Square | Use, open, talk, search, pick up |
| Triangle | Lift or drop a body; otherwise holster the weapon |
| D-pad left / right | Previous / next weapon |
| D-pad up / down | Next ammo type / flashlight |
| L3 / R3 (PlayStation TV) | Run / centre the view |
| Select / Start | Mission / pause menu, with save and load |

You can change the buttons in the game's options. Options > Controls > Controller has the look speed, invert look (up and down) and the dead zones. The rear touchpad is not used.

## Known limits

- The whole story was played to the credits by an automatic run in an emulator, with test aids such as invulnerability. On a real Vita the same kind of run went from the first level to chapter 13, over several sessions. Nobody has finished the campaign by playing yet. Keep more than one save.
- This exact package, with its new controls, was tested in an emulator only.
- Of the ten levels measured on a real Vita with CapUnlocker, six averaged 58 to 60 FPS and four 53 to 57, with drops to about 42-45 for a couple of seconds.
- The death screen asks for F9, which the Vita does not have: any button opens the load screen. "Back" is selected there, so press Down and then Cross to reload.
- Sound plays on a real Vita, but nobody has checked its quality by ear there yet.
- Sleep and resume with the power button, antialiasing and PlayStation TV are untested. Multiplayer is not included.

## Reports

If the game freezes, close it with the PS button. **Before launching it again**, copy `ux0:data/nolf2/log.txt`: every launch erases it. After a crash, add the newest `ux0:data/psp2core-*.psp2dmp`. [Open an issue](https://github.com/robin994/PSVita-Releases/issues) with those files, your Vita model, whether CapUnlocker is installed, the level and objective, and what you were doing. A photo helps.
