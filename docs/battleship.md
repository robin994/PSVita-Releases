# BattleShip Vita installation

[Downloads and extractor](../README.md#game-ports) · [Stable release](https://github.com/robin994/battleship-vita/releases/tag/1.4) · [AdHoc test](https://github.com/robin994/battleship-vita/releases/tag/1.5.2)

Use your own **Super Smash Bros. for Nintendo 64, US NTSC v1.0** dump in big-endian `.z64` format. The Vita cannot extract it. Use 1.4 for stable play or 1.5.2 for AdHoc testing. Both players need the same build.

## Prepare the data on a computer

Install Git, Bash, CMake, a C++ compiler, Python 3, Pillow and zip. The extractor needs Torch and the repository's asset definitions. A GitHub source ZIP omits the submodules. Clone the matching tag with Git, replacing `1.4` with `1.5.2` for the test build.

```sh
git clone --branch 1.4 --recurse-submodules https://github.com/robin994/battleship-vita.git
cd battleship-vita
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install Pillow
bash scripts/extract-vita-data.sh "/path/to/baserom.us.z64"
```

## Transfer and launch

1. In VitaShell, use USB or FTP to copy the **contents** of `dist/vita-data-deploy/ux0/data/battleship/` into `ux0:data/battleship/`.
2. Check for `ux0:data/battleship/BattleShip.o2r` and PNGs in `ux0:data/battleship/assets/css_icons/`. If either is missing, check the extractor output before continuing.
3. Transfer the matching `battleship.vpk`, open it in VitaShell and confirm installation.
4. Launch from LiveArea. Allow two to three minutes for the first shader compilation. Wait for the progress bar to finish.

Optional texture packs are on the release page. Copy only one ZIP, still compressed, to `ux0:data/battleship/mods/`. Start without a pack when troubleshooting.

[Upstream installation notes](https://github.com/robin994/battleship-vita#generating-and-installing-the-required-data-battleshipo2r--assets)
