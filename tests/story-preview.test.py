#!/usr/bin/env python3
"""
The "story" design layer and its preview home page (29 Nov 2026).

Locks the guard-rails agreed before the redesign, so the new look cannot
quietly break what the live site relies on:
  - the layer is opt-in: every rule in assets/story.css is scoped to
    body.story, and no live page loads it until the swap is decided
  - the preview is unlisted (noindex) and uses the generated chrome only
  - no class name the chrome's scripts look for (.top, .mast, .brand, .mark)
    is reused for decoration in the preview's own markup
  - only photos cleared for public pages sit in assets/story/ (no picture
    with participants' faces until consent is confirmed)
  - every visible string on the preview is a dictionary key
"""
import os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(p): return open(os.path.join(ROOT, p), encoding="utf-8").read()
fail = []

css = re.sub(r"/\*.*?\*/", " ", read("assets/story.css"), flags=re.S)
for sel, _ in re.findall(r"([^{}@]+)\{([^{}]*)\}", css):
    for one in sel.split(","):
        one = one.strip()
        if one and not re.search(r"(^|\s)body\.story\b", one) and not one.startswith(("from", "to")) and not re.match(r"^\d", one):
            fail.append("assets/story.css: rule not scoped to body.story: %s" % one[:60])

LIVE = ["index.html", "flood-response.html", "iec.html", "referral-directory.html",
        "resources.html", "videos.html", "contact-us.html", "access-explained.html"]
for p in LIVE:
    if "story.css" in read(p):
        fail.append("%s loads story.css before the swap was decided" % p)

pv = read("preview/home.html")
for need in ('<meta name="robots" content="noindex, nofollow">', '<body class="story">',
             '<!--NAV:top homepreview-->', '<!--NAV:foot homepreview-->', '<!--NAV:help home-->',
             'assets/story.css'):
    if need not in pv:
        fail.append("preview/home.html lacks %s" % need)
own = re.sub(r"<!--NAV:(top|foot|help) [a-z0-9]+-->.*?<!--/NAV-->", "", pv, flags=re.S)
for cls in re.findall(r'class="([^"]*)"', own):
    for c in cls.split():
        if c in ("top", "mast", "brand", "mark"):
            fail.append("preview/home.html reuses the chrome hook class .%s" % c)
if "goatcounter" in pv:
    fail.append("preview/home.html must not be counted")

CLEARED = {"valley-1920.jpg", "valley-960.jpg", "damage.jpg", "ward.jpg",
           "iec-display.jpg", "iec-poster.jpg", "plenary.jpg"}
have = set(os.listdir(os.path.join(ROOT, "assets", "story")))
if have - CLEARED:
    fail.append("assets/story holds photos not cleared for public pages: %s" % sorted(have - CLEARED))
for src in re.findall(r'src="(assets/story/[^"]+)"', pv):
    if os.path.basename(src) not in have:
        fail.append("preview/home.html points at a missing photo %s" % src)
    if os.path.getsize(os.path.join(ROOT, src)) > 400 * 1024:
        fail.append("%s is over 400 KB" % src)

body = re.sub(r"<(script|style|svg)[^>]*>.*?</\1>", "", own, flags=re.S)
body = re.sub(r"<!--.*?-->", "", body, flags=re.S)
body = body.split("<body", 1)[1]
loose = [t.strip() for t in re.findall(r">([^<]+)<", body) if re.search(r"[A-Za-z]{3}", t)]
if loose:
    fail.append("preview/home.html carries loose English: %s" % loose[:3])

nav = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "nav.py"), "check"],
                     cwd=ROOT, capture_output=True, text=True)
if nav.returncode != 0:
    fail.append("tools/nav.py check fails")

if fail:
    print("story preview: FAIL")
    for f in fail: print("  " + f)
    sys.exit(1)
print("story preview: OK (layer scoped, live pages untouched, %d cleared photos)" % len(have))
