#!/usr/bin/env python3
"""Visitor meter guard (added 29 Nov 2026).

The public pages carry the GoatCounter meter exactly once, served from
assets/goatcounter.js (count.v4.js, pinned by SHA-256 so a silent upstream
change cannot ship), and the footer pages carry the plain-language line
foot.visits. Internal pages (noindex) and the learning pipeline pages with
their own CSP carry no meter. Run from the repository root.
"""
import hashlib, io, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIN = "b9f5c4c04edb8802d7b73f479a2f532f52367b633b56a09a224fc659fde86c03"
METER = ["index.html", "flood-response.html", "iec.html", "referral-directory.html",
         "resources.html", "videos.html", "contact-us.html", "access-explained.html"]
FOOT = METER[:7]
NO_METER = ["architecture.html", "layer3.html", "method.html",
            "coordination/index.html", "coordination/admin.html", "coordination/inbox.html",
            "dashboard/index.html", "preview/iec-feedback.html", "preview/referral-pathway.html",
            "learn/index.html", "assets/iec/pfa-learning-v1/index.html"]
SNIP = re.compile(r'<script data-goatcounter="https://[a-z0-9-]+\.goatcounter\.com/count" '
                  r'async src="assets/goatcounter\.js"></script>')
fail = []
def read(p): return io.open(os.path.join(ROOT, p), encoding="utf-8").read()
h = hashlib.sha256(open(os.path.join(ROOT, "assets/goatcounter.js"), "rb").read()).hexdigest()
if h != PIN: fail.append("assets/goatcounter.js SHA-256 %s != pinned %s" % (h, PIN))
codes = set()
for p in METER:
    s = read(p); m = SNIP.findall(s)
    if len(m) != 1: fail.append("%s: meter found %d times, expected 1" % (p, len(m)))
    codes.update(re.findall(r'https://([a-z0-9-]+)\.goatcounter\.com', s))
    if p in FOOT and s.count('data-i18n="foot.visits"') != 1:
        fail.append("%s: footer line foot.visits missing" % p)
if len(codes) > 1: fail.append("more than one GoatCounter code: %s" % sorted(codes))
for p in NO_METER:
    if os.path.exists(os.path.join(ROOT, p)) and "goatcounter" in read(p):
        fail.append("%s: internal/learning page must not carry the meter" % p)
if '"foot.visits": "' not in read("assets/i18n-strings.js"):
    fail.append("assets/i18n-strings.js: English string foot.visits missing")
for f in fail: print("FAIL", f)
print("visitor meter: %s" % ("FAIL" if fail else "OK (%d pages, code %s)" % (len(METER), ",".join(sorted(codes)))))
sys.exit(1 if fail else 0)
