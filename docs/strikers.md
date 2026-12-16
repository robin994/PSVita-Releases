# Strikers Vita installation

[Downloads, PSARC script and configuration](../README.md#game-ports) · [Full v1.5.0 setup](https://github.com/robin994/strikersVita/blob/v1.5.0/ASSET_SETUP.md)

Use your own uncompressed GameCube ISO or GCM of **Super Mario Strikers / Mario Smash Football**. The converter recognizes G4QE01, G4QP01 and G4QJ01. Reserve at least 8 GiB beyond the image on the computer and about 2 GiB plus application and save space on Vita.

## Build and verify sms.psarc

On macOS, Linux or WSL2, install Python 3.10+, CMake 3.24+, a C++20 compiler, FFmpeg with libx264 and AAC, and ffprobe. The first conversion needs Internet access. The PSARC script builds two converters from the matching source tree.

Extract the [v1.5.0 project ZIP](https://github.com/robin994/strikersVita/archive/refs/tags/v1.5.0.zip) and run these commands from its root, substituting your disc path.

```sh
python3 smstrikers-port/tools/prepare_strikers_vita.py --iso "/path/to/game.iso" --output local-data/sms.psarc
python3 smstrikers-port/tools/prepare_strikers_vita.py --verify local-data/sms.psarc
```

Keep the adjacent JSON report on the computer for verification. A renamed ISO or an old WAVC archive will not provide the MP4 movies this build expects.

## Install on Vita

1. Check that VitaShell is installed and the shader compiler is at `ur0:data/libshacccg.suprx`. See [ShaRKF00D](https://github.com/OsirizX/ShaRKF00D) for extraction. [CapUnlocker](https://github.com/robin994/strikersVita/blob/v1.5.0/README.md#capunlocker-for-best-performance) is optional for performance.
2. Transfer and install the full `strikers_vita.vpk` with VitaShell.
3. Copy the intact archive to `ux0:data/strikersVita/sms.psarc`. Back up any custom settings and copy the matching `strikers.ini` to `ux0:data/strikersVita/strikers.ini`.
4. Launch from LiveArea. If movies fail, verify the archive again and check that the converter and VPK versions match.
