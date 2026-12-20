#!/usr/bin/env python3
"""Build the MXV9 PATCHES website catalog from root-level GoldHEN XML files."""
from __future__ import annotations
import json
import os
import re
import time
import urllib.request
import xml.etree.ElementTree as ET
from io import BytesIO
from pathlib import Path
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parents[1]
COVERS = ROOT / "covers"
ASSETS = ROOT / "assets"
COVERS.mkdir(exist_ok=True)
ASSETS.mkdir(exist_ok=True)
USER_AGENT = "MXV9-Patches-Catalog/1.1 (+https://github.com/MatheoV9/PS4-Game-Patches)"

# Curated PS4 front-cover images. These take priority over generic Store artwork.
# Sources were selected by matching the exact game and PS4 edition.
COVER_OVERRIDES = {
    "CUSA32600": "https://cdn11.bigcommerce.com/s-xs1cevxe43/images/stencil/1280x1280/products/2772/13501/armored-core-vi-fires-of-rubicon-ps4__55800.1701801351.png?c=2",
    "CUSA33151": "https://brunovideo.re/1761-large_default/assassin-s-creed-mirage-ps4.jpg",
    "CUSA02010": "https://cdn.cimri.io/image/1200x1200/dying-light-ps4_42905017.jpg",
    "CUSA18723": "https://rihappy.vtexassets.com/arquivos/ids/2612198/Jogo-PS4---Elden-Ring---Sony-0.jpg?v=637823539212870000",
    "CUSA18008": "https://i5.walmartimages.com/seo/Resident-Evil-Village-PlayStation-4_f8ef9d0b-65b5-4b0e-b182-58b28661cca0.f40b3a114210a1717e172e35db5a58c9.jpeg?odnBg=FFFFFF&odnHeight=768&odnWidth=768",
}
PUBLISHERS = {
    "Elden Ring": "FromSoftware",
    "Resident Evil Village": "Capcom",
    "Assassin's Creed Mirage": "Ubisoft",
    "Armored Core VI: Fires of Rubicon": "FromSoftware",
    "Dying Light": "Techland",
}

def request_json(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as response:
        return json.loads(response.read().decode("utf-8", "replace"))

def image_urls(data):
    found = []
    def walk(value, parent_key=""):
        if isinstance(value, dict):
            for key, child in value.items():
                key_lower = str(key).lower()
                if isinstance(child, str) and child.startswith("http") and any(word in key_lower for word in ("url", "image", "icon", "thumbnail")):
                    if not any(ext in child.lower() for ext in (".mp4", ".webm", ".m3u8")):
                        hint = (key_lower + " " + parent_key).lower()
                        score = 0
                        if any(word in hint for word in ("portrait", "cover", "master", "box", "product")):
                            score += 5
                        if any(word in hint for word in ("hero", "banner", "background", "screenshot", "logo", "icon")):
                            score -= 8
                        found.append((score, child))
                else:
                    walk(child, key_lower)
        elif isinstance(value, list):
            for child in value:
                walk(child, parent_key)
    walk(data)
    seen = set()
    result = []
    for _, url in sorted(found, key=lambda item: item[0], reverse=True):
        if url not in seen:
            seen.add(url)
            result.append(url)
    return result

def normalize_cover(data: bytes) -> bytes | None:
    """Reject tiny/non-image assets and crop square retailer thumbnails to the box art."""
    try:
        image = Image.open(BytesIO(data)).convert("RGB")
        width, height = image.size
        if width < 350 or height < 450:
            return None

        # Many retailers place the vertical PS4 case on a white square canvas.
        # Trim only near-white outer margins, preserving the actual cover.
        background = Image.new("RGB", image.size, (255, 255, 255))
        diff = ImageChops.difference(image, background).convert("L")
        mask = diff.point(lambda value: 255 if value > 28 else 0)
        bounds = mask.getbbox()
        if bounds:
            left, top, right, bottom = bounds
            if (right-left) >= width * 0.45 and (bottom-top) >= height * 0.65:
                image = image.crop(bounds)
        width, height = image.size
        ratio = width / height
        if not (0.48 <= ratio <= 0.82 and height >= 450):
            return None
        output = BytesIO()
        image.save(output, format="JPEG", quality=92, optimize=True)
        return output.getvalue()
    except Exception:
        return None

def download_image(url: str, destination: Path) -> bool:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "image/jpeg,image/png,image/webp,*/*;q=0.8"})
        with urllib.request.urlopen(req, timeout=25) as response:
            data = response.read(12 * 1024 * 1024 + 1)
        if len(data) > 12 * 1024 * 1024 or not data:
            return False
        normalized = normalize_cover(data)
        if normalized is None:
            print("  rejected image: not a valid vertical game cover")
            return False
        destination.write_bytes(normalized)
        return True
    except Exception as exc:
        print(f"  image unavailable: {exc}")
        return False

def find_cover(title_id: str, title: str) -> str | None:
    destination = COVERS / f"{title_id}.jpg"

    # Offline/local rebuilds: keep the cover already in the repo.
    if os.environ.get("SKIP_COVER_REFRESH") == "1":
        if destination.exists():
            print("  cover: reused existing file (SKIP_COVER_REFRESH=1)")
            return f"./covers/{title_id}.jpg"
        print("  cover: placeholder (SKIP_COVER_REFRESH=1, no local file)")
        return None

    # Always refresh curated covers so old, incorrectly detected files are replaced.
    override = COVER_OVERRIDES.get(title_id)
    if override and download_image(override, destination):
        print("  cover: curated PS4 front cover")
        return f"./covers/{title_id}.jpg"

    # For new Title IDs, query the matching PlayStation Store product only.
    # A candidate is accepted only after image validation and vertical-crop checks.
    for country, language in (("us", "en"), ("gb", "en"), ("br", "pt")):
        url = f"https://store.playstation.com/store/api/chihiro/00_09_000/titlecontainer/{country}/{language}/999/{title_id}_00"
        try:
            data = request_json(url)
            for candidate in image_urls(data):
                if download_image(candidate, destination):
                    print(f"  cover: validated PlayStation Store image ({country})")
                    return f"./covers/{title_id}.jpg"
        except Exception as exc:
            print(f"  Store lookup {country}: {exc}")

    print("  cover: placeholder (no verified front cover found)")
    return None

def compact_tags(options):
    names = [item["name"].lower() for item in options]
    tags = []
    if any("fps" in name or "frame" in name for name in names):
        tags.append("Performance")
    if any("resolution" in name or "scale" in name or "720p" in name or "1080p" in name for name in names):
        tags.append("Resolution")
    return tags or ["PS4 Patch"]

README_BEGIN = "<!-- BEGIN GENERATED PATCH LIST -->"
README_END = "<!-- END GENERATED PATCH LIST -->"

def render_readme_section(games) -> str:
    lines = [README_BEGIN, "", "## Available patches", ""]
    lines.append(f"{len(games)} game" + ("s" if len(games) != 1 else "") + " in the catalog. Browse them with cover art on the [website](https://matheov9.github.io/PS4-Game-Patches/).")
    lines.append("")
    lines.append("| Game | Title ID | Game update | Patch file |")
    lines.append("|---|---|---|---|")
    for game in games:
        anchor = re.sub(r"[^a-z0-9 -]", "", game["title"].lower()).replace(" ", "-")
        lines.append(f"| [{game['title']}](#{anchor}) | `{game['titleId']}` | {game['appVersion']} | [`{game['file']}`]({game['file']}) |")
    lines.append("")
    for game in games:
        lines.append(f"### {game['title']}")
        lines.append("")
        lines.append(f"- **Title ID:** `{game['titleId']}`")
        lines.append(f"- **Game update (AppVer):** {game['appVersion']}")
        lines.append(f"- **Patch file:** [`{game['file']}`]({game['file']})")
        lines.append(f"- **Publisher:** {game['publisher']}")
        lines.append("")
        lines.append("| Option | Notes |")
        lines.append("|---|---|")
        for option in game["options"]:
            notes = "<br>".join(option["notes"]).replace("|", "\\|") or "—"
            lines.append(f"| {option['name']} | {notes} |")
        lines.append("")
    lines.append(README_END)
    return "\n".join(lines)

def update_readme(games) -> None:
    readme = ROOT / "README.md"
    if not readme.exists():
        print("README.md not found, skipping.")
        return
    text = readme.read_text(encoding="utf-8")
    if README_BEGIN not in text or README_END not in text:
        print("README.md has no generated-section markers, skipping.")
        return
    start = text.index(README_BEGIN)
    end = text.index(README_END) + len(README_END)
    updated = text[:start] + render_readme_section(games) + text[end:]
    if updated != text:
        readme.write_text(updated, encoding="utf-8")
        print("Updated README.md patch list.")
    else:
        print("README.md patch list already up to date.")

def main():
    games = []
    for path in sorted(ROOT.glob("CUSA*.xml")):
        if not re.fullmatch(r"CUSA\d{5}\.xml", path.name, re.IGNORECASE):
            continue
        try:
            root = ET.parse(path).getroot()
            title_id = (root.findtext("./TitleID/ID") or "").strip().upper()
            if title_id != path.stem.upper() or not re.fullmatch(r"CUSA\d{5}", title_id):
                raise ValueError("Title ID does not match filename")
            metadata = root.findall("./Metadata")
            if not metadata:
                raise ValueError("No Metadata entries")
            title = (metadata[0].get("Title") or title_id).strip()
            app_version = (metadata[0].get("AppVer") or "Unknown").strip().lstrip("0") or "0"
            options = []
            seen_options = set()
            for entry in metadata:
                name = (entry.get("Name") or "Unnamed patch").strip()
                if name in seen_options:
                    continue
                seen_options.add(name)
                note = (entry.get("Note") or "").strip()
                lines = [line.strip() for line in re.split(r"\\n|\n", note) if line.strip()]
                options.append({"name": name, "notes": lines})
            cover = find_cover(title_id, title)
            games.append({
                "titleId": title_id,
                "title": title,
                "appVersion": app_version,
                "file": path.name,
                "publisher": PUBLISHERS.get(title, "PlayStation"),
                "author": (metadata[0].get("Author") or "MXV9").strip(),
                "options": options,
                "tags": compact_tags(options),
                "cover": cover,
            })
            print(f"Indexed {path.name}: {title} ({len(options)} options)")
        except Exception as exc:
            raise SystemExit(f"ERROR in {path.name}: {exc}")
    games.sort(key=lambda game: game["title"].casefold())
    catalog = {"schemaVersion": 2, "generatedAt": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "games": games}
    (ROOT / "catalog.json").write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Generated catalog.json with {len(games)} games.")
    update_readme(games)

if __name__ == "__main__":
    main()
