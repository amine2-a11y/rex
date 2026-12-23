# Amine PS4 — Offline Cache Build

This build keeps the supplied PS4 exploit implementation and payload binaries unchanged. It improves the offline asset cache and local hosting only.

## Important: first-time cache setup

Offline use is **not possible on the very first visit**. The PS4 browser must open this page once while connected to the host so its Application Cache can download every listed file. Keep the browser cache; do not clear website data after caching.

## Local host (recommended for offline use)

1. Put this folder on a computer connected to the same local network as the PS4.
2. Run `python host.py` from this folder.
3. Find the computer's LAN IPv4 address and open `http://COMPUTER-IP:8080/` in the PS4 browser while the computer and PS4 are on the same network.
4. Wait until the page reports that the cache is ready / cached. Reload once if the browser reports an update is ready, then wait for the cache event.
5. Test by disconnecting the computer's internet connection (keep the local Wi-Fi/LAN between PS4 and computer active) and reload the same URL.

If hosting from a computer is not available, publish the folder on a static HTTPS host, open it once online, and wait for the cache to finish. Static hosts must serve `cache.appcache` with MIME type `text/cache-manifest`; some hosts do not support legacy AppCache correctly.

## Offline limits

- The cache stores the files listed in `cache.appcache`; uncached network requests are not allowed by this manifest.
- AppCache is a legacy browser feature. Support varies by browser/firmware, so this package cannot guarantee offline caching on every PS4 system version.
- The first cache download requires a connection to the host. Offline means subsequent launches after a successful cache download.
- This is not a firmware compatibility update. The exploit code's existing support check remains unchanged (up to firmware 14.02 in the supplied source).
- Do not treat a displayed cache status as proof that the exploit itself is compatible or will succeed.

## Included

- Original PS4 exploit scripts and payload binaries from the supplied archive
- Complete runtime file list in `cache.appcache`
- Local HTTP host with the required AppCache MIME type and manifest revalidation headers

## Credits

See `CREDITS.md` for upstream project and researcher credits.
