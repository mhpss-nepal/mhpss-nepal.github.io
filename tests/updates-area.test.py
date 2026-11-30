#!/usr/bin/env python3
"""
The Updates area (30 Nov 2026): updates.html lists the issues of MHPSS Nepal
Update, one page per story, starting with Issue 1 (updates-issue-1.html).

Locks what the publication brief of 30 Nov 2026 asked for, so a later edit
cannot quietly undo it:
  - both pages sit on the story layer with the generated chrome, and every
    rule in assets/updates.css is scoped to body.story
  - only photographs without participants' faces are published here (faces
    wait for consent); each is under 400 KB and carries no EXIF
  - the PDF is the single final file of Issue 1, byte for byte
  - the public text states no frequency ("weekly", "monthly" ...), no
    internal note codes (FM-/MM-), no personal address, and does not name
    the organisation that verifies directory entries; the contact block
    is the only place an address appears (Adib's WHO address, 30 Nov 2026)
  - the Referral Directory link is the partner route of the form; the
    workshop entry page closed on 30 Nov 2026 and is never linked
"""
import hashlib, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(p): return open(os.path.join(ROOT, p), encoding="utf-8").read()
fail = []

PAGES = {"updates.html": "updates", "updates-issue-1.html": "update1"}
for p, key in PAGES.items():
    t = read(p)
    for need in ('<body class="story">', 'href="assets/story.css"', 'href="assets/updates.css"',
                 '<!--NAV:top %s-->' % key, '<!--NAV:foot %s-->' % key, 'class="sv-notes"',
                 'href="hub/"', 'href="form/"', 'data-goatcounter='):
        if need not in t:
            fail.append("%s lacks %s" % (p, need))
    if "referral-directory-workshop" in t:
        fail.append("%s links the closed workshop entry page" % p)
    if re.search(r"[\w.]+@[\w.]+\.\w+", re.sub(r"<script.*?</script>", "", t, flags=re.S)):
        fail.append("%s carries an email address" % p)

u1 = read("updates-issue-1.html")
if 'href="form/preview/referral-directory.html"' not in u1:
    fail.append("updates-issue-1.html: the Referral Directory form link is not the partner route")
if u1.count('href="https://forms.cloud.microsoft/e/jn3Vg5TLkA"') != 1:
    fail.append("updates-issue-1.html: the contribution form link is missing or changed")
if 'href="updates-issue-1.html"' not in read("index.html"):
    fail.append("index.html: the Latest activities card does not link to Issue 1")

css = re.sub(r"/\*.*?\*/", " ", read("assets/updates.css"), flags=re.S)
for sel, _ in re.findall(r"([^{}@]+)\{([^{}]*)\}", css):
    for one in sel.split(","):
        one = one.strip()
        if one and not re.search(r"(^|\s)body\.story\b", one):
            fail.append("assets/updates.css: rule not scoped to body.story: %s" % one[:60])
if re.search(r"text-align\s*:\s*left", css):
    fail.append("assets/updates.css sets running text ragged (the site justifies it)")

# photographs: no participants' faces until consent is confirmed (brief §4)
CLEARED = {"iec-display-1400.jpg", "iec-display-800.jpg", "health-talk-guide-1400.jpg",
           "health-talk-guide-800.jpg", "grief-poster.jpg"}
d = os.path.join(ROOT, "assets", "updates", "issue-1")
have = set(os.listdir(d))
if have - CLEARED:
    fail.append("assets/updates/issue-1 holds photos not cleared (faces wait for consent): %s" % sorted(have - CLEARED))
for f in have:
    b = open(os.path.join(d, f), "rb").read()
    if len(b) > 400 * 1024:
        fail.append("%s is over 400 KB" % f)
    if b"Exif" in b[:4096]:
        fail.append("%s still carries EXIF data" % f)

PDF = "assets/updates/mhpss-nepal-update-issue-1-december-2026.pdf"
# 30 Nov 2026: the final file of Issue 1 (sha256 0a58f8a0...) with only its metadata
# title cleaned of an internal label, as decided by Adib; text and pages unchanged.
SHA = "852351125e0e65c8652ad77dcf75b121a66129ecc2b5f29ddeb5391b18b1d647"
if hashlib.sha256(open(os.path.join(ROOT, PDF), "rb").read()).hexdigest() != SHA:
    fail.append("%s is not the final file of Issue 1" % PDF)

# the public text of the area (both languages, whatever exists)
js = subprocess.run(["node", "-e",
    "global.window={};require(process.argv[1]);const t=window.I18N_STRINGS;"
    "const o={};for(const l of ['en','ne'])for(const k in t[l])if(/^(u1\\.|upd\\.)/.test(k))o[l+':'+k]=t[l][k];"
    "console.log(JSON.stringify(o))", os.path.join(ROOT, "assets", "i18n-strings.js")],
    capture_output=True, text=True)
if js.returncode != 0:
    fail.append("could not read assets/i18n-strings.js: %s" % js.stderr[:200])
else:
    text = json.loads(js.stdout)
    if not any(k.startswith("en:u1.") for k in text):
        fail.append("no u1.* strings in the dictionary")
    # The contact block is the one place a person and an address may appear
    # (decided by Adib, 30 Nov 2026: his WHO address, as in the PDF). Change it
    # at handover, when the assignment ends.
    CONTACT = "adib.asrori@who.int"
    for k, v in text.items():
        if k.endswith(":u1.contact"):
            if re.findall(r"[\w.]+@[\w.]+\.\w+", v) not in ([CONTACT], [CONTACT, CONTACT]):
                fail.append("%s carries an address other than the agreed contact" % k)
            continue
        for pat, why in ((r"(?i)\b(weekly|monthly|fortnightly|every week|every month)\b", "states a frequency"),
                         (r"\b(FM|MM)-\d", "carries an internal note code"),
                         (r"[\w.]+@[\w.]+\.\w+", "carries an email address"),
                         (r"(?i)CMC-Nepal[^.]*verif", "names who verifies directory entries"),
                         (r"(?i)MHPSS support", "writes 'MHPSS support'")):
            if re.search(pat, v):
                fail.append("%s %s" % (k, why))

if fail:
    print("updates area: FAIL")
    for f in fail: print("  " + f)
    sys.exit(1)
print("updates area: OK (2 pages, %d cleared photos, PDF is the final file)" % len(have))
