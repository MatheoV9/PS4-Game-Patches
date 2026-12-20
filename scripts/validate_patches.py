#!/usr/bin/env python3
"""Sanity-check the GoldHEN patch XML files before they reach the catalog."""
from __future__ import annotations
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ADDRESS = re.compile(r"^0x[0-9a-fA-F]+$")
HEX_VALUE = re.compile(r"^[0-9a-fA-F]+$")

def check(path: Path) -> list[str]:
    problems: list[str] = []
    try:
        root = ET.parse(path).getroot()
    except ET.ParseError as error:
        return [f"not valid XML: {error}"]

    if root.tag != "Patch":
        problems.append(f"root element is <{root.tag}>, expected <Patch>")

    title_id = (root.findtext("./TitleID/ID") or "").strip()
    if title_id.upper() != path.stem.upper():
        problems.append(f"TitleID <ID>{title_id}</ID> does not match the file name")
    if not re.fullmatch(r"CUSA\d{5}", title_id, re.IGNORECASE):
        problems.append(f"TitleID '{title_id}' is not a CUSAxxxxx id")

    entries = root.findall("./Metadata")
    if not entries:
        problems.append("no <Metadata> patch entries")

    titles, names = set(), set()
    for index, entry in enumerate(entries, 1):
        label = entry.get("Name") or f"entry {index}"
        titles.add((entry.get("Title") or "").strip())
        if not (entry.get("Name") or "").strip():
            problems.append(f"entry {index}: missing Name")
        elif entry.get("Name").strip() in names:
            problems.append(f"entry {index}: duplicate Name '{entry.get('Name').strip()}'")
        else:
            names.add(entry.get("Name").strip())
        if not (entry.get("Note") or "").strip():
            problems.append(f"{label}: missing Note (the website shows it as the description)")
        for attribute in ("Author", "PatchVer", "AppVer", "AppElf"):
            if not (entry.get(attribute) or "").strip():
                problems.append(f"{label}: missing {attribute}")
        app_version = (entry.get("AppVer") or "").strip()
        if app_version and not re.fullmatch(r"\d{2}\.\d{2}", app_version):
            problems.append(f"{label}: AppVer '{app_version}' should look like 01.47")

        lines = entry.findall("./PatchList/Line")
        if not lines:
            problems.append(f"{label}: no <Line> entries")
        seen_addresses = set()
        for line in lines:
            address = (line.get("Address") or "").strip()
            value = (line.get("Value") or "").strip()
            kind = (line.get("Type") or "").strip()
            if not ADDRESS.fullmatch(address):
                problems.append(f"{label}: invalid Address '{address}'")
            elif address in seen_addresses:
                problems.append(f"{label}: Address {address} is patched twice in the same option")
            else:
                seen_addresses.add(address)
            if not kind:
                problems.append(f"{label}: Line {address} has no Type")
            if kind == "bytes":
                if not HEX_VALUE.fullmatch(value) or len(value) % 2:
                    problems.append(f"{label}: Line {address} has an invalid byte Value '{value}'")

    if len(titles) > 1:
        problems.append(f"entries disagree on the game Title: {sorted(titles)}")
    return problems

def main() -> int:
    files = sorted(ROOT.glob("CUSA*.xml"))
    if not files:
        print("No patch files found.")
        return 1
    failed = 0
    for path in files:
        problems = check(path)
        if problems:
            failed += 1
            print(f"FAIL {path.name}")
            for problem in problems:
                print(f"  - {problem}")
        else:
            print(f"ok   {path.name}")
    print(f"\n{len(files) - failed}/{len(files)} patch files passed.")
    return 1 if failed else 0

if __name__ == "__main__":
    sys.exit(main())
