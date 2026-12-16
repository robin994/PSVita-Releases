# Tekken Tag Native installation preview

[Release status](../README.md#game-ports)

**Awaiting first release.** No VPK or PSARC tool is available here yet. These paths describe the development build and may change before release. Installation cannot be completed until the VPK is available.

## Prepare your disc

Use your own **Tekken Tag Tournament for PlayStation 2, USA v2.00 (SLUS-20001)**. The expected `SLUS_200.01` executable is 2,873,728 bytes with SHA-1 `c7ad9a022bdc836827a0cc093f91b4281836f2bb`. Other revisions are unsupported.

## Once a package is available

1. Check the release notes for changes and install the game VPK with VitaShell. The development title ID is `TTTNATV01`.
2. Choose one data layout under `ux0:data/tekken-tag-native/`.
   - **With movies** — use the matching PC converter with FFmpeg and libx264 to create `tekken.psarc`. Copy the intact file to `ux0:data/tekken-tag-native/tekken.psarc`.
   - **Without movies** — place a single ISO or BIN/CUE pair in the data directory, retaining the filenames referenced by the CUE. Alternatively, copy the extracted disc tree into `iso/`, preserving `SLUS_200.01`, `TEKKEN.BIN`, `SYSTEM.CNF` and `IRX/`.
3. Launch from LiveArea and allow the initial disc check to finish. If an old archive is detected, check for a leftover `tekken.psarc` before trying another layout.
