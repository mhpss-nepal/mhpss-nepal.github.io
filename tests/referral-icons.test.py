"""Map pins per kind of place on the Referral Directory (1 December 2026).

Locks: the icon set loads before the map; every kind has a glyph and a
colour that holds white at 4.5:1 or more; a hospital keeps its old pin;
a helpline never becomes a pin; a sensitive place (safe house, child
shelter) is never pinned.
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
icons = (ROOT / "assets/referral-icons.js").read_text(encoding="utf-8")
page = (ROOT / "referral-directory.html").read_text(encoding="utf-8")
mapjs = (ROOT / "assets/referral-map.js").read_text(encoding="utf-8")
find = (ROOT / "assets/referral-find.js").read_text(encoding="utf-8")
bad = []

i, j = page.find('<script src="assets/referral-icons.js">'), page.find('<script src="assets/referral-map.js">')
if i < 0 or j < 0 or i > j:
    bad.append("referral-icons.js must load before referral-map.js")

def lum(h):
    c = [int(h[k:k + 2], 16) / 255 for k in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]

kinds = re.findall(r'\{ k: "([A-Z-]+)",.*?color: "(#[0-9a-f]{6})", glyph: "(\w+)"(, noPin: true)?', icons)
codes = [k for k, _, _, _ in kinds]
for need in ("FAC-HF", "SCH", "ORG", "HC", "COM", "FAC-GOV", "TEL", "OTH"):
    if need not in codes:
        bad.append("missing kind " + need)
for k, col, glyph, nopin in kinds:
    if (1.05 / (lum(col) + 0.05)) < 4.5:
        bad.append(k + " colour below 4.5:1 against white")
    if (glyph + ":") not in icons:
        bad.append(k + " glyph " + glyph + " not defined")
    if k == "TEL" and not nopin:
        bad.append("TEL must be list-only (noPin)")
if 'kind === "FAC-HF"' not in mapjs or "return pinSvg" not in mapjs:
    bad.append("a hospital must keep the original pin")
if "e.pin && !e.sensitive" not in find:
    bad.append("sensitive places must never be pinned")

if bad:
    print("referral icons: FAIL\n  " + "\n  ".join(bad)); sys.exit(1)
print("referral icons: OK (%d kinds, hospital pin unchanged, sensitive never pinned)" % len(kinds))
