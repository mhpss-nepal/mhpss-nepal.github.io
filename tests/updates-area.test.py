#!/usr/bin/env python3
"""
The Updates area (30 Nov 2026): updates.html lists the issues of MHPSS Nepal
Update, one page per story, starting with Issue 1 (updates-issue-1.html).

Locks what the publication brief of 30 Nov 2026 asked for, so a later edit
cannot quietly undo it:
  - both pages sit on the story layer with the generated chrome, and every
    rule in assets/updates.css is scoped to body.story
  - only the photographs listed as cleared are published (the group and
    workshop photos cleared for Issue 1, 30 Nov 2026); each is under 400 KB and
    carries no EXIF
  - the update is read as a web page: no PDF download (30 Nov 2026);
    the newest issue is a whole-card link in Latest activities on the home page
  - the public text states no frequency ("weekly", "monthly" ...), no
    internal note codes (FM-/MM-), no personal address, and does not name
    the organisation that verifies directory entries; the contact block
    is the only place an address appears (the coordination support's WHO address, 30 Nov 2026)
  - the Referral Directory link is the partner route of the form; the
    workshop entry page closed on 30 Nov 2026 and is never linked
"""
import json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(p): return open(os.path.join(ROOT, p), encoding="utf-8").read()
fail = []

PAGES = {"updates.html": "updates", "updates-issue-1.html": "update1", "updates-msp-journey.html": "mspjourney",
         "updates-issue-2.html": "update2"}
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
if u1.count('href="https://forms.cloud.microsoft/e/jn3Vg5TLkA"') < 1:
    fail.append("updates-issue-1.html: the contribution form link is missing or changed")
# Latest activities opens with the NEWEST story of the Updates area (the first entry of
# tools/updates.py ISSUES): MHPSS Nepal Update Issue 2 since 18 Dec 2026.
if '<a class="sv-card up-card" href="updates-issue-2.html">' not in read("index.html"):
    fail.append("index.html: Latest activities does not open with the newest story card")

css = re.sub(r"/\*.*?\*/", " ", read("assets/updates.css"), flags=re.S)
for sel, _ in re.findall(r"([^{}@]+)\{([^{}]*)\}", css):
    for one in sel.split(","):
        one = one.strip()
        if one and not re.search(r"(^|\s)body\.story\b", one):
            fail.append("assets/updates.css: rule not scoped to body.story: %s" % one[:60])
for sel, body in re.findall(r"([^{}@]+)\{([^{}]*)\}", css):
    if re.search(r"text-align\s*:\s*left", body) and not re.search(r"\bh[1-4]\s*$", sel.strip()):
        fail.append("assets/updates.css sets running text ragged (only titles may be): %s" % sel.strip()[:60])

# photographs: only the ones listed here are published. Faces of participants
# were held until consent was confirmed; on 30 Nov 2026 the group photo and
# the workshop photos were cleared for the Issue 1 page by the convener.
# A new photograph is added here deliberately, never by dropping it in.
CLEARED = {"group-1400.jpg", "group-800.jpg", "plenary-panel-800.jpg", "plenary-presentation-800.jpg",
           "iec-table-participants-800.jpg", "plenary-room-800.jpg", "iec-display-800.jpg", "grief-poster.jpg"}
d = os.path.join(ROOT, "assets", "updates", "issue-1")
have = set(os.listdir(d))
if have - CLEARED:
    fail.append("assets/updates/issue-1 holds photos not listed as cleared: %s" % sorted(have - CLEARED))
for f in have:
    b = open(os.path.join(d, f), "rb").read()
    if len(b) > 400 * 1024:
        fail.append("%s is over 400 KB" % f)
    if b"Exif" in b[:4096]:
        fail.append("%s still carries EXIF data" % f)

# 10 Dec 2026: the MSP roll-out story. WHO Country Office Nepal photographs are cleared
# for WHO platforms only (Communications, 4 Dec 2026), so this page carries none of them
# until Communications agrees; it uses the coordination support's own ToT 1 photographs
# (9-10 December) and CMC-Nepal photographs of the 4-5 November workshops.
CLEARED_MSP = {"tot-room-1600.jpg", "tot-room-800.jpg", "tot-welcome-800.jpg", "tot-manual-800.jpg",
               "tot-msp-intro-800.jpg", "tot-day2-reflection-800.jpg", "tot-donor-roleplay-800.jpg",
               "tot-donor-room-800.jpg", "nov-treasure-hunt-800.jpg", "nov-group-work-800.jpg",
               "nov-group-photo-800.jpg"}
d2 = os.path.join(ROOT, "assets", "updates", "msp-journey")
have2 = set(os.listdir(d2))
if have2 - CLEARED_MSP:
    fail.append("assets/updates/msp-journey holds photos not listed as cleared: %s" % sorted(have2 - CLEARED_MSP))
for f in have2:
    b = open(os.path.join(d2, f), "rb").read()
    if len(b) > 400 * 1024:
        fail.append("%s is over 400 KB" % f)
    if b"Exif" in b[:4096]:
        fail.append("%s still carries EXIF data" % f)
have |= have2

PDF = "assets/updates/mhpss-nepal-update-issue-1-december-2026.pdf"
# The page IS the newsletter (30 Nov 2026): no issue is offered
# as a PDF download on the website, and no PDF of an issue sits in the repository.
for p in PAGES:
    if re.search(r'href="[^"]+\.pdf"', read(p)):
        fail.append("%s offers a PDF: the update is read as a page" % p)
if any(f.endswith(".pdf") for f in os.listdir(os.path.join(ROOT, "assets", "updates"))):
    fail.append("assets/updates holds a PDF of an issue")

# the public text of the area (both languages, whatever exists)
js = subprocess.run(["node", "-e",
    "global.window={};require(process.argv[1]);const t=window.I18N_STRINGS;"
    "const o={};for(const l of ['en','ne'])for(const k in t[l])if(/^(u1\\.|mj\\.|upd\\.)/.test(k))o[l+':'+k]=t[l][k];"
    "console.log(JSON.stringify(o))", os.path.join(ROOT, "assets", "i18n-strings.js")],
    capture_output=True, text=True)
if js.returncode != 0:
    fail.append("could not read assets/i18n-strings.js: %s" % js.stderr[:200])
else:
    text = json.loads(js.stdout)
    if not any(k.startswith("en:u1.") for k in text):
        fail.append("no u1.* strings in the dictionary")
    # The contact block is the one place a person and an address may appear
    # (30 Nov 2026: the WHO address of the coordination support). Change it
    # at handover, when the assignment ends.
    CONTACT = "adib.asrori@who.int"
    for k, v in text.items():
        if k.endswith(":u1.contact") or k.endswith(":mj.contact"):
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

# the issues are listed once, in tools/updates.py, and generated everywhere
upd = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "updates.py"), "check"],
                     cwd=ROOT, capture_output=True, text=True)
if upd.returncode != 0:
    fail.append("tools/updates.py check fails:\n" + upd.stdout[-600:])

if fail:
    print("updates area: FAIL")
    for f in fail: print("  " + f)
    sys.exit(1)
print("updates area: OK (3 pages, %d cleared photos, read as pages, no PDF)" % len(have))
