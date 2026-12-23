# Amine PS4 — GitHub Pages + Offline Cache

This package is prepared for GitHub Pages. It is **not** a local-server package.

## Publish to GitHub Pages
1. Open the GitHub repository that will host this project.
2. Upload the *contents* of this ZIP to the publishing root (the same folder that contains `index.html`). Do not upload the ZIP itself and do not leave everything nested inside an extra folder.
3. In **Settings → Pages**, select the publishing branch and `/ (root)` (or the exact folder where `index.html` was uploaded), then save.
4. Wait for the Pages deployment to finish. Open the exact URL shown in **Settings → Pages → Visit site**. A project site normally uses `https://USERNAME.github.io/REPOSITORY/`.
5. On PS4, connect to the internet, open the GitHub Pages URL, and keep the browser open until the page reports `OFFLINE READY` / cache completion.
6. Only after the first successful cache, disconnect the PS4 from the internet and reopen the same bookmarked URL to test offline mode.

## Important limits
- GitHub Pages is an online host. It cannot load for the very first time with no internet or when DNS cannot resolve `github.io`.
- Offline mode is possible only after all manifest assets have been downloaded successfully and the PS4 browser retains its AppCache data.
- The screenshot error `0x00000006 / Couldn't resolve host name` occurs before the page loads; it is a DNS/network/hostname resolution failure, not an AppCache progress failure.
- The legacy AppCache API is browser-dependent. If the PS4 browser does not support it or GitHub Pages does not deliver the manifest correctly, GitHub hosting alone cannot guarantee offline launch.
- This package does not certify firmware compatibility or exploit stability.

## Cache manifest
`index.html` references `cache.appcache`; the manifest uses relative paths so it works under a GitHub project path such as `/REPOSITORY/`. Keep the listed folder structure unchanged. Whenever a cached file changes, update the manifest and clear/reinstall the browser cache for a clean test.
