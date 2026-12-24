# The Operative: No One Lives Forever for PS Vita

[Public beta v0.1.0-beta.1](https://github.com/robin994/PSVita-Releases/releases/tag/ports/no-one-lives-forever/v0.1.0-beta.1) · [All ports](../README.md#game-ports)

This is a public test. The VPK contains no game data: you need your own **No One Lives Forever: Game of the Year Edition** for PC, English, updated to 1.004.

This add-on is not made by or supported by Monolith Productions, or any of its affiliates and subsidiaries.

## Requirements

- PS Vita with HENkaku/taiHEN and VitaShell, and about 1.2 GB free on `ux0:`.
- HENkaku Settings > **Enable Unsafe Homebrew**.
- `libshacccg.suprx` in `ur0:data/` (get it with [ShaRKBR33D](https://github.com/Rinnegatamante/ShaRKBR33D)).
- No other plugin is needed.

## Install

1. Install [no-one-lives-forever-v0.1.0-beta.1.vpk](https://github.com/robin994/PSVita-Releases/releases/download/ports/no-one-lives-forever/v0.1.0-beta.1/no-one-lives-forever-v0.1.0-beta.1.vpk) with VitaShell. The title ID is `NOLF10002`.
2. Copy these files from your PC installation to `ux0:data/nolf/`:
   `NOLF.REZ`, `NOLF2.REZ`, `NOLFGOTY.REZ`, `NOLFCRES003.REZ`, `nolfu003.rez`, `ltmsg.dll`, `defaults.cfg`, `defctrls.cfg`
3. Do not copy the `autoexec.cfg` from your PC: the game installs its own Vita settings at the first start. Leave out mods and widescreen patches.
4. Launch the game. After a level loads, press Cross to begin.

Coming from a private test build? Back up `ux0:data/nolf/Save/`, then install over it. Your settings and saves are kept.

## Controls

| Button | Action |
| --- | --- |
| Left / right stick | Move / look |
| R | Fire |
| L | Scope, if the weapon has one: zoom in, next zoom level, out |
| Cross / Circle | Jump, skip cutscene / crouch |
| Square / Triangle | Use, open, talk / reload |
| D-pad left, right | Previous, next weapon |
| D-pad up / down | Change ammo type / flashlight |
| Select / Start | Objectives / menu |

You can change the buttons in the game's options. To go back to the default settings, close the game, delete `ux0:data/nolf/autoexec.cfg` and start again.

## Other languages

The game text is in English. If you own a localized edition, copy its `CRes.dll` to `ux0:data/nolf/lang/` and rename it `fr.dll`, `de.dll`, `it.dll`, `es.dll`, `pl.dll`, `sv.dll` or `ru.dll`. Then choose Options > Interface > Text language. Voices stay in English.

## Known limits

- An earlier test build loaded every level on a real Vita in an automatic run without crashing. This exact package was tested in an emulator only, and nobody has finished the campaign by playing yet. Keep more than one save.
- Typical speed in that run was above 60 fps with the limiter off. Expect drops right after loading and in busy fights.
- Antialiasing (Options > Display) lowers the frame rate and needs a restart.
- The intro videos do not play. Multiplayer is untested. PlayStation TV is untested.

## Reports

If the game freezes, wait 30 seconds, then close it. Before launching it again, copy `ux0:data/nolf/log.txt`: every launch erases it. [Open an issue](https://github.com/robin994/PSVita-Releases/issues) with the log, the mission and what you were doing. After a crash, add the newest `ux0:data/psp2core-*.psp2dmp`. If text is cut off or a sound is missing, say where; a screenshot helps.
