# PS4 Resolution & Performance Patches

Resolution and performance patches for selected PS4 games.

## Resident Evil Village

- **Title ID:** CUSA18008
- **Game update:** 1.14
- **Patch file:** `CUSA18008.xml`

### Available options

| Option | Description |
|---|---|
| Resolution Scale: 83% | Approx. 1594x896 |
| Resolution Scale: 67% | Approx. 1286x724 |
| Resolution Scale: 50% | Approx. 960x540 |
| Resolution Scale: 25% | Approx. 480x270 |

These patches lower the internal rendering resolution and may improve performance, at the cost of image quality. Listed resolutions are approximate and have not been confirmed as exact output dimensions.

## Assassin's Creed Mirage

- **Title ID:** CUSA33151
- **Game update:** 1.11
- **Patch file:** `CUSA33151.xml`

### Available options

| Option | Description |
|---|---|
| 60 FPS Unlock | Unlocks the frame rate up to 60 FPS. |
| Resolution Scale: 83% | Approx. 1594x896 |
| Resolution Scale: 67% | Approx. 1286x724 |
| Resolution Scale: 50% | Approx. 960x540 |
| Skip Intro Screens | Skips the initial intro screens. |

The 60 FPS option removes the original frame rate limitation, but actual performance may vary depending on the console and in-game conditions. Resolution patches lower the internal rendering resolution and may improve performance, at the cost of image quality. Listed resolutions are approximate.

## Armored Core VI: Fires of Rubicon

- **Title ID:** CUSA32600
- **Game update:** 1.09
- **Patch file:** `CUSA32600.xml`

### Available options

| Option | Description |
|---|---|
| Resolution Patch: 720p | Sets the frame buffer resolution to 1280x720 on PS4 Base and PS4 Pro consoles. |
| 60 FPS Unlock | Unlocks the frame rate in Base PS4 mode by using the Pro console flip mode. |

The 720p resolution patch may improve performance, at the cost of image quality. Enable only one resolution patch at a time and restart the game after enabling it. The 60 FPS option unlocks the frame rate, but actual performance may vary depending on the console and in-game conditions. Restart the game after enabling it.

## Dying Light

- **Title ID:** CUSA02010
- **Game update:** 1.47
- **Patch file:** `CUSA02010.xml`

### Available options

| Option | Description |
|---|---|
| 60 FPS | Forces the game's frame interval to 60 FPS by changing the VSync interval from 2 to 1. |
| Resolution: 720p | Lowers the rendering resolution from 1080p to 720p. |
| Disable Chromatic Aberration | Removes the chromatic aberration (color fringing) post-processing effect. |

The 60 FPS patch changes the frame interval; actual performance may vary depending on the console and in-game conditions. Leave it disabled if you prefer the original 30 FPS behavior. The 720p patch lowers rendering resolution and may improve performance at the cost of image quality; restart the game after enabling it. Leave it disabled to retain 1080p. The chromatic aberration patch removes the color-fringing effect; leave it disabled if you want to keep the original effect.

## Elden Ring

- **Title ID:** CUSA18723
- **Game update:** 1.24
- **Patch file:** `CUSA18723.xml`

### Available options

| Option | Description |
|---|---|
| 60 FPS Unlock | Removes the frame rate limit, allowing the game to run at up to 60 FPS. Actual performance may vary depending on the console and in-game conditions. |
| 30 FPS Fix (Proper Frame Pacing) | Caps the frame rate at 30 FPS and forces a 30 Hz flip rate for proper frame pacing, at the cost of slightly increased input latency. |
| Resolution: 720p | Fixes the render resolution to 1280x720 on Base/Slim PS4 and PS4 Pro. |
| Resolution: 1080p | Fixes the render resolution to 1920x1080 on PS4 Pro. |
| Skip Intro Logos | Skips the startup logos. |

The 60 FPS and 30 FPS patches are mutually exclusive; do not enable them together. Enable only one resolution patch at a time and restart the game after enabling or changing resolution settings. Leave a patch disabled to retain the game's default behavior for that setting.

## Installation

1. Copy the desired XML file into `data/GoldHEN/patches/xml`.
2. Enable the desired patch options.
3. Enable **only one** resolution patch at a time.
4. Restart the game after enabling or changing patches.

**Author:** MXV9

:)


## Disclaimer

This is an unofficial, non-commercial project and is not affiliated with or endorsed by Sony or any game developer or publisher.

All trademarks and copyrights belong to their respective owners. Patches are provided "AS IS", without warranties, and used at your own risk.

No original game files or copyrighted assets are distributed.


## Website automation

The GitHub Pages website is generated from the XML patch files in the repository root.

### Add a new game

1. Upload the new `CUSAxxxxx.xml` file to the repository root (the same folder as this README).
2. Make sure the filename matches the `<TitleID><ID>` value inside the XML.
3. Commit the file to the `main` branch.
4. GitHub Actions validates the XML, reads the game title, AppVer and patch option names, then rebuilds `catalog.json`.
5. The catalog builder looks up the cover using the public PlayStation Store title-container endpoint. If no image is available, it tries a fallback image for known games and otherwise uses a placeholder.
6. The website updates after GitHub Pages publishes the generated catalog. The XML download button points to the XML file in this repository.

You do not need to edit `index.html` or `catalog.json` when adding a game. Check the **Actions** tab if the new game does not appear. The workflow can also be started manually with **Update patch website catalog → Run workflow**.

Cover images found by the builder are saved locally in `covers/`, so the website does not depend on the PlayStation Store image URL staying unchanged. Sony's Store endpoint is unofficial/undocumented and may change; if a cover cannot be found, add a direct image URL to `COVER_OVERRIDES` in `scripts/build_catalog.py` and rerun the workflow.
