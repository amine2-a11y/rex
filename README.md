# Amine PS4

PS4-only offline web exploit project based on the supplied Wobkot source.

## Included
- PlayStation 4 implementation (`src/ps4/`)
- PS4 payload files supplied in the original archive
- Offline application cache manifest
- New Amine PS4 interface

## Run locally
1. Keep the folder structure unchanged.
2. Run `python host.py` on a local computer.
3. Open `https://<computer-ip>` in the PS4 browser (same network).

This repository contains the original exploit implementation and payload binaries. The new interface does not add firmware support or alter exploit offsets. The supplied PS4 implementation checks support in its own code; verify the target firmware against the source before use.

## Credits
Original Wobkot project authors and upstream exploit researchers remain credited in the source project. See `CREDITS.md`.
