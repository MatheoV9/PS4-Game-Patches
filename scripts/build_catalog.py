#!/usr/bin/env python3
"""Build the MXV9 PATCHES website catalog from root-level GoldHEN XML files."""
from __future__ import annotations
import json
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COVERS = ROOT / "covers"
ASSETS = ROOT / "assets"
COVERS.mkdir(exist_ok=True)
ASSETS.mkdir(exist_ok=True)
USER_AGENT = "MXV9-Patches-Catalog/1.0 (+https://github.com/MatheoV9/PS4-Game-Patches)"

# Fallbacks for the five games already in the catalog. New games are looked up
# automatically through the public PlayStation Store title-container endpoint.
COVER_OVERRIDES = {
    "CUSA18723": "https://i5.walmartimages.com/asr/2943541b-6a17-4ec7-8c31-5edb27120291.db3621c14c1e4a550c9ce2d6db565678.jpeg?odnBg=FFFFFF&odnHeight=2000&odnWidth=2000",
    "CUSA18008": "https://i5.walmartimages.com/seo/Resident-Evil-Village-PlayStation-4_f8ef9d0b-65b5-4b0e-b182-58b28661cca0.f40b3a114210a1717e172e35db5a58c9.jpeg?odnBg=FFFFFF&odnHeight=768&odnWidth=768",
    "CUSA33151": "https://brunovideo.re/1761-large_default/assassin-s-creed-mirage-ps4.jpg",
    "CUSA32600": "https://cdn.hmv.com/r/w-640/hmv/files/03/0397939f-4390-4f35-9344-e509ceb6739e.jpg",
    "CUSA02010": "https://media.gamestop.com/i/gamestop/10111372/Dying-Light---PlayStation-4?fmt=auto&h=768&w=768",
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
                        score = 0
                        hint = (key_lower + " " + parent_key).lower()
                        if any(word in hint for word in ("portrait", "cover", "master", "box", "product")):
                            score += 5
                        if any(word in hint for word in ("hero", "banner", "background", "screenshot")):
                            score -= 3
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

def download_image(url: str, destination: Path) -> bool:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "image/avif,image/webp,image/apng,image/svg+xml,image/*,*/*;q=0.8"})
        with urllib.request.urlopen(req, timeout=25) as response:
            data = response.read(12 * 1024 * 1024 + 1)
            content_type = response.headers.get("Content-Type", "").lower()
        if len(data) > 12 * 1024 * 1024 or not data:
            return False
        valid = data.startswith(b"\xff\xd8\xff") or data.startswith(b"\x89PNG\r\n\x1a\n") or data[:6] in (b"GIF87a", b"GIF89a") or data[:4] == b"RIFF" and data[8:12] == b"WEBP"
        if not valid and "image/" not in content_type:
            return False
        if not valid:
            return False
        destination.write_bytes(data)
        return True
    except Exception as exc:
        print(f"  image unavailable: {exc}")
        return False

def find_cover(title_id: str, title: str) -> str | None:
    destination = COVERS / f"{title_id}.jpg"
    if destination.exists() and destination.stat().st_size > 1000:
        return f"./covers/{title_id}.jpg"
    # Sony's public legacy Store title-container endpoint accepts CUSA Title IDs.
    for country, language in (("us", "en"), ("gb", "en"), ("br", "pt")):
        url = f"https://store.playstation.com/store/api/chihiro/00_09_000/titlecontainer/{country}/{language}/999/{title_id}_00"
        try:
            data = request_json(url)
            candidates = image_urls(data)
            for candidate in candidates:
                if download_image(candidate, destination):
                    print(f"  cover: PlayStation Store ({country})")
                    return f"./covers/{title_id}.jpg"
        except Exception as exc:
            print(f"  Store lookup {country}: {exc}")
    fallback = COVER_OVERRIDES.get(title_id)
    if fallback and download_image(fallback, destination):
        print("  cover: saved fallback image")
        return f"./covers/{title_id}.jpg"
    print("  cover: placeholder (no reliable image found)")
    return None

def compact_tags(options):
    names = [item.lower() for item in options]
    tags = []
    if any("fps" in name or "frame" in name for name in names):
        tags.append("Performance")
    if any("resolution" in name or "scale" in name or "720p" in name or "1080p" in name for name in names):
        tags.append("Resolution")
    if any("intro" in name or "chromatic" in name for name in names):
        tags.append("Utilities")
    return tags or ["PS4 Patch"]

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
            for entry in metadata:
                name = (entry.get("Name") or "Unnamed patch").strip()
                if name not in options:
                    options.append(name)
            cover = find_cover(title_id, title)
            games.append({
                "titleId": title_id,
                "title": title,
                "appVersion": app_version,
                "file": path.name,
                "publisher": PUBLISHERS.get(title, "PlayStation"),
                "options": options,
                "tags": compact_tags(options),
                "cover": cover,
            })
            print(f"Indexed {path.name}: {title} ({len(options)} options)")
        except Exception as exc:
            raise SystemExit(f"ERROR in {path.name}: {exc}")
    games.sort(key=lambda game: game["title"].casefold())
    catalog = {"schemaVersion": 1, "generatedAt": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "games": games}
    (ROOT / "catalog.json").write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Generated catalog.json with {len(games)} games.")

if __name__ == "__main__":
    main()
