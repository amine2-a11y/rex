# Amine PS4 — Offline Local Host

This package is prepared to be hosted **locally** from a PC on the same network as the PS4. The PC serves the project; the PS4 does not need internet access to load the page after the local host is running.

## Start the local host

1. Extract the complete ZIP on a Windows/Linux computer. Do not move files out of their folders.
2. Connect the PC and PS4 to the same router/Wi-Fi network.
3. Install Python 3 if it is not already installed.
4. Run `run-host-windows.bat` on Windows, or run `python3 host.py` on Linux/macOS.
5. If Windows blocks port 443, run the batch file as Administrator. Alternatively use port 8443:
   - Windows CMD: `set AMINE_PORT=8443` then `python host.py`
   - Linux/macOS: `AMINE_PORT=8443 python3 host.py`
6. On the PS4 browser, open the exact HTTPS address printed by the host, for example `https://192.168.1.20:443/` (or `:8443` if selected).
7. The supplied certificate is self-signed. The browser may show a certificate warning; this is expected for this local test host. Do not use this certificate for public hosting.

## Offline cache

- The legacy AppCache manifest is retained for compatibility with the original PS4 WebKit host.
- The manifest explicitly lists the page, JavaScript files, workers, exploit scripts, and supplied payload files.
- Let the first cache download finish while connected to the local host. The page should report cache progress and then `OFFLINE READY`.
- After the first successful cache, test by disconnecting the PC from the internet (leave the PC and PS4 on the same local network). The local server still needs to be running to serve the initial page; the cached copy is intended for reloads when the local host is temporarily unavailable, subject to PS4 browser AppCache support.

## Important checks

- Run `python check_offline.py` to verify that every file listed in `cache.appcache` exists and that local references resolve.
- This is a packaging/offline-host repair, **not a firmware compatibility or exploit-stability certification**. The exploit implementation and binary payloads were preserved unchanged.
- The payload selection buttons in the supplied UI are not connected to a payload-loading routine in the supplied `kernel.js`; selecting a file only changes the UI selection. This repair does not invent a payload execution mechanism.
- Do not run activation on a console unless the exploit is confirmed for that exact firmware. Kernel exploits can freeze or shut down a console.
