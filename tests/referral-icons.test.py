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


# ---- schools (1 December 2026): every pin inside its palika, nobody named
import json
geo_t = (ROOT / "assets/referral-geo.js").read_text(encoding="utf-8")
G = json.loads(geo_t[geo_t.index("{", geo_t.index("window.REFERRAL_GEO")):geo_t.rindex("}") + 1])
sx, sy = G["transform"]["scale"]; tx, ty = G["transform"]["translate"]
ARCS = []
for a in G["arcs"]:
    x = y = 0; pts = []
    for dx, dy in a:
        x += dx; y += dy; pts.append((x * sx + tx, y * sy + ty))
    ARCS.append(pts)
def _arc(i): return ARCS[i] if i >= 0 else ARCS[~i][::-1]
def _ring(ix):
    pts = []
    for i in ix:
        a = _arc(i); pts += a[1:] if pts else a
    return pts
def _polys(s): return [[_ring(r) for r in s["a"]]] if s["t"] == "Polygon" else [[_ring(r) for r in p] for p in s["a"]]
def _in(x, y, r):
    c = False
    for i in range(len(r)):
        x1, y1 = r[i]; x2, y2 = r[i - 1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c
PAL = {p["p"]: p for p in G["pal"]}
def inside(pc, lon, lat):
    return any(_in(lon, lat, po[0]) and not any(_in(lon, lat, h) for h in po[1:]) for po in _polys(PAL[pc]))
st = (ROOT / "assets/referral-schools.js").read_text(encoding="utf-8")
SCH = json.loads(st[st.index("{", st.index("window.REFERRAL_SCHOOLS")):st.rindex("}") + 1])
if '<script src="assets/referral-schools.js">' not in page:
    bad.append("referral-schools.js is not loaded on the page")
for e in SCH["entries"]:
    if set(e) - {"id", "name", "district", "pcode", "ward", "pin"}:
        bad.append(e["id"] + " carries a field that is not allowed: " + ", ".join(sorted(set(e) - {"id", "name", "district", "pcode", "ward", "pin"})))
    if e["pcode"] not in PAL or not e["pcode"].startswith(e["district"]):
        bad.append(e["id"] + " palika code does not match the map")
        continue
    pn = e["pin"]
    if not inside(e["pcode"], pn["lon"], pn["lat"]):
        bad.append(e["id"] + " pin lies outside its palika")
    if pn.get("src") not in ("osm", "palika", "school"):
        bad.append(e["id"] + " pin source unknown")
    if pn.get("src") != "school" and pn.get("confirmed"):
        bad.append(e["id"] + " only the school itself can confirm a pin")
if not SCH.get("confirm_by"):
    bad.append("schools need a confirm_by date")


# 3 December 2026: a school pin is grey until the school confirms, then the
# school colour; confirmation is read from the public shn_status collection
# (school id and time only)
_ic = open("assets/referral-icons.js", encoding="utf-8").read()
_fd = open("assets/referral-find.js", encoding="utf-8").read()
if 'var GREY = "#7b868c"' not in _ic or "stroke=\"' + GREY" not in _ic:
    bad.append("a provisional pin must be drawn grey")
if "documents/shn_status" not in _fd or "provisional: !!(pin && !pin.confirmed && !ok)" not in _fd:
    bad.append("a confirmed school must leave the grey state")

if bad:
    print("referral icons: FAIL\n  " + "\n  ".join(bad)); sys.exit(1)
print("referral icons: OK (%d kinds, hospital pin unchanged, sensitive never pinned, %d school pins inside their palikas)" % (len(kinds), len(SCH["entries"])))
