# MXV9 Patches — PS4 Resolution & Performance Patches

[![Website](https://img.shields.io/badge/website-MXV9%20Patches-ff82b9)](https://matheov9.github.io/PS4-Game-Patches/)
[![Catalog](https://github.com/MatheoV9/PS4-Game-Patches/actions/workflows/update-catalog.yml/badge.svg)](https://github.com/MatheoV9/PS4-Game-Patches/actions/workflows/update-catalog.yml)
[![Platform](https://img.shields.io/badge/platform-PS4%20%7C%20PS4%20Pro-73e5df)](https://matheov9.github.io/PS4-Game-Patches/)

GoldHEN patches for PlayStation 4: frame rate unlocks, resolution scaling and visual-quality tweaks for selected games.

**Browse the catalog with cover art and per-option notes at [matheov9.github.io/PS4-Game-Patches](https://matheov9.github.io/PS4-Game-Patches/).**

All patches are written and tested by **MXV9** on a PS4 Slim running firmware 13.52.

## Requirements

- A jailbroken PS4 with **GoldHEN 2.3** or newer (the patch loader is part of GoldHEN).
- The game installed at the exact update version (**AppVer**) listed for each patch. A different update moves the memory addresses, so the patch will not apply.

## Installation

1. Download the XML file for your game from the table below, or from the [website](https://matheov9.github.io/PS4-Game-Patches/).
2. Copy it to your PS4 — by USB or FTP — into `/data/GoldHEN/patches/xml`.
3. Launch the game, press and hold the **Touchpad** to open the GoldHEN menu, and enable the options you want under **Game Patches**.
4. Restart the game so the changes take effect.

> [!IMPORTANT]
> Enable only **one** resolution patch at a time, and never enable a 60 FPS unlock together with a 30 FPS frame-pacing fix. Leave an option disabled to keep the game's default behaviour for that setting.

Unlocked frame rates and lowered resolutions trade image quality or stability for performance; actual results vary by game, scene and console model.

<!-- BEGIN GENERATED PATCH LIST -->

## Available patches

5 games in the catalog. Browse them with cover art on the [website](https://matheov9.github.io/PS4-Game-Patches/).

| Game | Title ID | Game update | Patch file |
|---|---|---|---|
| [Armored Core VI: Fires of Rubicon](#armored-core-vi-fires-of-rubicon) | `CUSA32600` | 1.09 | [`CUSA32600.xml`](CUSA32600.xml) |
| [Assassin's Creed Mirage](#assassins-creed-mirage) | `CUSA33151` | 1.11 | [`CUSA33151.xml`](CUSA33151.xml) |
| [Dying Light](#dying-light) | `CUSA02010` | 1.47 | [`CUSA02010.xml`](CUSA02010.xml) |
| [Elden Ring](#elden-ring) | `CUSA18723` | 1.24 | [`CUSA18723.xml`](CUSA18723.xml) |
| [Resident Evil Village](#resident-evil-village) | `CUSA18008` | 1.14 | [`CUSA18008.xml`](CUSA18008.xml) |

### Armored Core VI: Fires of Rubicon

- **Title ID:** `CUSA32600`
- **Game update (AppVer):** 1.09
- **Patch file:** [`CUSA32600.xml`](CUSA32600.xml)
- **Publisher:** FromSoftware

| Option | Notes |
|---|---|
| Resolution Patch (720p) | Sets the frame buffer resolution to 720p (1280x720) on Base and Pro consoles to improve performance.<br>Enable only ONE resolution patch at a time and restart the game after enabling. |
| 60 FPS Unlock | Unlocks the framerate in Base PS4 mode by using the Pro console flip mode.<br>Restart the game after enabling. |

### Assassin's Creed Mirage

- **Title ID:** `CUSA33151`
- **Game update (AppVer):** 1.11
- **Patch file:** [`CUSA33151.xml`](CUSA33151.xml)
- **Publisher:** Ubisoft

| Option | Notes |
|---|---|
| 60 FPS | Forces the game to run at 60FPS.<br>Leave patch disabled if 30FPS is desired. |
| Resolution Scale: 83% | Fixes the render resolution to 83% of the output resolution (~1594x896 at 1080p).<br>Leave patch disabled if dynamic resolution is desired. |
| Resolution Scale: 67% | Fixes the render resolution to 67% of the output resolution (~1286x724 at 1080p).<br>Leave patch disabled if dynamic resolution is desired. |
| Resolution Scale: 50% | Fixes the render resolution to 50% of the output resolution (~960x540 at 1080p).<br>Leave patch disabled if dynamic resolution is desired. |
| Skip Intro Screens | Skips the startup logos and warning screens.<br>Leave patch disabled if the intro screens are desired. |

### Dying Light

- **Title ID:** `CUSA02010`
- **Game update (AppVer):** 1.47
- **Patch file:** [`CUSA02010.xml`](CUSA02010.xml)
- **Publisher:** Techland

| Option | Notes |
|---|---|
| 60 FPS | Forces the game's frame interval to 60 FPS (vsync interval 1 instead of 2).<br>Leave patch disabled if 30 FPS is desired. |
| Resolution: 720p | Lowers the render resolution from 1080p to 720p to improve performance.<br>Restart the game after enabling.<br>Leave patch disabled if 1080p is desired. |
| Disable Chromatic Aberration | Removes the chromatic aberration (color fringing) post-processing effect.<br>Leave patch disabled if the effect is desired. |

### Elden Ring

- **Title ID:** `CUSA18723`
- **Game update (AppVer):** 1.24
- **Patch file:** [`CUSA18723.xml`](CUSA18723.xml)
- **Publisher:** FromSoftware

| Option | Notes |
|---|---|
| 60 FPS | Unlocks the framerate to 60FPS on Base/Slim PS4 and PS4 Pro.<br>Leave patch disabled if 30FPS is desired. |
| 30 FPS Fix (Proper Frame Pacing) | Caps the framerate to 30FPS with proper frame pacing (forces a 30Hz flip rate), at the cost of slightly increased input latency.<br>Do NOT enable together with the 60 FPS patch.<br>Leave patch disabled if the default framerate is desired. |
| Resolution: 720p (PS4 and PS4 Pro) | Fixes the render resolution to 720p (1280x720) on Base/Slim PS4 and PS4 Pro to improve performance.<br>Enable only ONE resolution patch at a time and restart the game after enabling.<br>Leave patch disabled if the default resolution is desired. |
| Resolution: 1080p (PS4 Pro) | Fixes the render resolution to 1080p (1920x1080) on PS4 Pro to improve performance.<br>Enable only ONE resolution patch at a time and restart the game after enabling.<br>Leave patch disabled if the default resolution is desired. |
| Skip Intro Logos | Skips the startup logos.<br>Leave patch disabled if the intro logos are desired. |

### Resident Evil Village

- **Title ID:** `CUSA18008`
- **Game update (AppVer):** 1.14
- **Patch file:** [`CUSA18008.xml`](CUSA18008.xml)
- **Publisher:** Capcom

| Option | Notes |
|---|---|
| Resolution Scale: 83% (approximately 1594x896) | Lowers the internal render resolution to 83% of 1080p (approximately 1594x896) to improve performance.<br>Enable only ONE resolution patch at a time and restart the game after enabling.<br>Method based on illusion's RE4 Remake patch. |
| Resolution Scale: 67% (approximately 1286x724) | Lowers the internal render resolution to 67% of 1080p (approximately 1286x724) to improve performance.<br>Enable only ONE resolution patch at a time and restart the game after enabling.<br>Method based on illusion's RE4 Remake patch. |
| Resolution Scale: 50% (approximately 960x540) | Lowers the internal render resolution to 50% of 1080p (approximately 960x540) to improve performance.<br>Enable only ONE resolution patch at a time and restart the game after enabling.<br>Method based on illusion's RE4 Remake patch. |
| Resolution Scale: 25% (approximately 480x270) | Lowers the internal render resolution to 25% of 1080p (approximately 480x270) to improve performance.<br>Enable only ONE resolution patch at a time and restart the game after enabling.<br>Method based on illusion's RE4 Remake patch. |

<!-- END GENERATED PATCH LIST -->

## Repository layout

| Path | What it is |
|---|---|
| `CUSA*.xml` | The GoldHEN patch files. One per game, named after its Title ID. |
| `catalog.json` | Generated index used by the website. Do not edit by hand. |
| `covers/` | Cover art fetched for the website. Generated. |
| `index.html` | The website (GitHub Pages). |
| `scripts/build_catalog.py` | Builds `catalog.json`, the covers and the patch list in this README from the XML files. |

The catalog, the covers and the patch table above are rebuilt automatically by GitHub Actions whenever a patch XML changes, so the only file you edit when adding a game is the XML itself.

To rebuild locally without re-downloading cover art:

```bash
SKIP_COVER_REFRESH=1 python scripts/build_catalog.py
```

## Contributing a patch

Open an issue or a pull request with the XML file. It must follow the GoldHEN format, its `<ID>` has to match the file name, and every `Metadata` entry needs a clear `Name` and a `Note` explaining what the option does and when to leave it disabled — those notes are what the website shows.

## Disclaimer

Unofficial, non-commercial project. Not affiliated with or endorsed by Sony Interactive Entertainment or any game developer or publisher.

All trademarks and copyrights belong to their respective owners. No original game files or copyrighted assets are distributed here. Patches are provided "AS IS", without warranties, and used at your own risk.

**Author:** MXV9
