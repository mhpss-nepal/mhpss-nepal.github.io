#!/usr/bin/env python3
"""
The "story" design layer, live on the seven public pages since 29 Nov 2026
(direction C, approved by Adib on the preview page first).

Locks the guard-rails agreed before the redesign, so the new look cannot
quietly break what the live site relies on:
  - the layer is scoped: every rule in assets/story.css is under body.story,
    so pages outside the public band (method, architecture, preview, learn)
    are unaffected
  - each public page loads it, carries body.story and the generated chrome,
    and the masthead holds no hub or forms button (footer only)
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

PUBLIC = ["index.html", "flood-response.html", "iec.html", "referral-directory.html",
          "resources.html", "videos.html", "contact-us.html"]
for p in PUBLIC:
    t = read(p)
    if 'href="assets/story.css"' not in t:
        fail.append("%s does not load story.css" % p)
    if '<body class="story">' not in t:
        fail.append("%s lacks body.story" % p)
    if 'class="gbtn' in t:
        fail.append("%s carries a hub/forms button in the masthead" % p)
    if 'href="hub/"' not in t or 'href="form/"' not in t:
        fail.append("%s lost the partner tools in the footer" % p)
    if 'class="sv-notes"' not in t:
        fail.append("%s footer notices are not one paragraph" % p)
    if 'class="jump"' in t:
        fail.append("%s carries an On this page strip (removed 29 Nov 2026)" % p)
    if 'class="statusbar"' in t:
        fail.append("%s carries the event status strip (removed 29 Nov 2026)" % p)
for p in ["method.html", "architecture.html", "layer3.html", "access-explained.html"]:
    if "story.css" in read(p):
        fail.append("%s loads story.css but is not a public band page" % p)

pv = read("index.html")
for need in ('<!--NAV:top home-->', '<!--NAV:foot home-->', '<!--NAV:help home-->',
             'data-goatcounter=', 'flood-response.html" + h'):
    if need not in pv:
        fail.append("index.html lacks %s" % need)
if 'noindex' in pv:
    fail.append("index.html must be indexable")
own = re.sub(r"<!--NAV:(top|foot|help) [a-z0-9]+-->.*?<!--/NAV-->", "", pv, flags=re.S)
for cls in re.findall(r'class="([^"]*)"', own):
    for c in cls.split():
        if c in ("top", "mast", "brand", "mark"):
            fail.append("index.html reuses the chrome hook class .%s" % c)

# group-*.jpg: the 24 Nov 2026 review workshop group photo, cleared for the
# Issue 1 page on 30 Nov and chosen by the convener as the home hero on
# 1 Dec 2026 (from the original IMG_1253, metadata removed).
CLEARED = {"valley-1920.jpg", "valley-960.jpg", "damage.jpg", "ward.jpg",
           "iec-display.jpg", "iec-poster.jpg", "plenary.jpg",
           "group-1920.jpg", "group-960.jpg"}
have = set(os.listdir(os.path.join(ROOT, "assets", "story")))
if have - CLEARED:
    fail.append("assets/story holds photos not cleared for public pages: %s" % sorted(have - CLEARED))
for src in re.findall(r'src="(assets/story/[^"]+)"', pv):
    if os.path.basename(src) not in have:
        fail.append("index.html points at a missing photo %s" % src)
    if os.path.getsize(os.path.join(ROOT, src)) > 400 * 1024:
        fail.append("%s is over 400 KB" % src)

body = re.sub(r"<(script|style|svg)[^>]*>.*?</\1>", "", own, flags=re.S)
body = re.sub(r"<!--.*?-->", "", body, flags=re.S)
body = body.split("<body", 1)[1]
loose = [t.strip() for t in re.findall(r">([^<]+)<", body) if re.search(r"[A-Za-z]{3}", t)]
if loose:
    fail.append("index.html carries loose English: %s" % loose[:3])

nav = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "nav.py"), "check"],
                     cwd=ROOT, capture_output=True, text=True)
if nav.returncode != 0:
    fail.append("tools/nav.py check fails")

if fail:
    print("story site: FAIL")
    for f in fail: print("  " + f)
    sys.exit(1)
print("story site: OK (7 public pages on the story layer, %d cleared photos)" % len(have))
