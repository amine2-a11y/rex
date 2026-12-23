#!/usr/bin/env python3
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
manifest = ROOT / "cache.appcache"
if not manifest.is_file():
    raise SystemExit("FAIL: cache.appcache is missing")

text = manifest.read_text(encoding="utf-8")
if not text.startswith("CACHE MANIFEST"):
    raise SystemExit("FAIL: invalid AppCache manifest header")

section = text.split("\nCACHE:\n", 1)[1].split("\nNETWORK:\n", 1)[0] if "\nNETWORK:\n" in text else text.split("\nCACHE:\n", 1)[1]
entries = [line.strip() for line in section.splitlines()
           if line.strip() and not line.lstrip().startswith("#")]
missing = [entry for entry in entries if not (ROOT / entry).is_file()]
print(f"Manifest entries: {len(entries)}")
if missing:
    print("Missing files:")
    for item in missing:
        print(" -", item)
    raise SystemExit(1)

html = (ROOT / "index.html").read_text(encoding="utf-8")
refs = re.findall(r"""(?:src|href)=["']([^"']+)["']""", html)
local_refs = [r for r in refs if not r.startswith(("http://", "https://", "data:", "#"))]
bad_refs = [r for r in local_refs if not (ROOT / r.split("?", 1)[0]).is_file()]
if bad_refs:
    print("Broken local HTML references:")
    for item in bad_refs:
        print(" -", item)
    raise SystemExit(1)

print("PASS: all AppCache entries exist.")
print("PASS: all local HTML src/href references exist.")
print("Note: this checks packaging only, not PS4 firmware compatibility.")
