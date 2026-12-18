#!/usr/bin/env python3
"""
MHPSS Nepal -- the site's navigation, written once and generated into every page
-------------------------------------------------------------------------------
The public website's masthead and bilingual nav band, its footer and its
helplines block, generated into every page. The coordination hub's dark side
rail -- a deliberately different shape, so that the working dashboard is never
mistaken for the public site -- has been generated in the hub's own repository
since 17 September 2026.

Before this, the nav band's seven items were all anchors into one page, so the
whole site looked like a single scrolling document. The band is now generated
from the tables below, so a link added here appears on every page and cannot
drift.

  apply    rewrite the block between the markers in every page
  check    fail if any page's block differs from what apply would write
           (the deploy guard runs this)

Markers, written once into each page by hand:
  <!--NAV:top KEY-->  ... <!--/NAV-->
  <!--NAV:foot KEY--> ... <!--/NAV-->   the website footer
  <!--NAV:help KEY--> ... <!--/NAV-->   the helplines, on two public pages
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# --------------------------------------------------------------- the website
# The public website follows mhpssmyanmar.org page for page (decided 16 Sep
# 2026; the model, and who reads each page, are recorded with the project
# documents). A public MHPSS site is for
# affected people and field partners -- materials, referral routes,
# resources, a way to make contact -- so these eight are the only items in
# the band. Pages with no Nepal content yet exist and say so plainly.
#
# np labels are DRAFT, like every other Nepali string on this site. Where the
# response's own documents use a word, that word is used: प्रतिकार्य,
# "IEC सामग्री" and रेफरल are the EDCD flood response report's own vocabulary;
# सेवा निर्देशिका (Service Directory, 3 Dec 2026) is a draft for the reviewer.
# They reach the translation worksheet as nav.band.<key>, and the check below
# refuses a band whose words differ from the dictionary's.
NAV = [
    ("home",      "Home",               "गृहपृष्ठ",          "./"),
    ("contact",   "Contact",            "सम्पर्क",             "contact-us.html"),
    ("flood",     "Flood Response",     "बाढी प्रतिकार्य",    "flood-response.html"),
    ("iec",       "IEC",                "IEC सामग्री",        "iec.html"),
    ("resources", "Resources",          "स्रोत सामग्री",       "resources.html"),
    # 3 Dec 2026: renamed Referral Directory -> MHPSS Service Directory (Adib).
    # The page address stays referral-directory.html so every link already
    # shared (hub, forms, QR sheets, Issue 1) still lands. Moved to keep the
    # information links alphabetical.
    ("referral",  "Service Directory",  "सेवा निर्देशिका",    "referral-directory.html"),
    # 30 Nov 2026: the Updates area (a list page plus one page per story),
    # agreed in the redesign of 29 Nov; its first story is MHPSS Nepal Update,
    # Issue 1. Placed alphabetically among the information links.
    ("updates",   "Updates",            "अपडेट",              "updates.html"),
    ("videos",    "Videos",             "भिडियो",             "videos.html"),
    # Dedicated action after the alphabetic information links; labels unchanged.
    ("learning",  "Learning",           "सिकाइ",              "learn/"),
]
PUBLIC = [k for k, _, _, _ in NAV]

# The design and method pages. They document the SYSTEM, not the response, so
# none of them is in the band -- putting them there is the mistake recorded in
# the Layer 3 handover. They hang off one footer link; on their own pages a
# thin strip under the band lets a reader move between the four and see where
# they are, without any of them posing as public content.
REFERENCE = [
    ("architecture", "architecture.html"),
    ("method",       "method.html"),
    ("access",       "access-explained.html"),
    ("layer3",       "layer3.html"),
]
REFKEYS = [k for k, _ in REFERENCE]

# In-page jump strips, only on pages long enough to need one. Labels are keys
# jump.<page>.<n> in the dictionary.
# 29 Nov 2026: the "On this page" strips on Flood Response and Referral
# Directory were removed. They appeared on two pages only, so the header was
# taller there than everywhere else and read as clutter. The section anchors
# (#helplines, #coordination, ...) stay in the pages, so every link into a
# section still lands. Add a page here only if the whole site gets strips.
JUMP = {}

# Unlisted draft pages (preview/) carry their own key so they get no jump
# strip, and light the band item of the page they preview.
BAND_ON = {"preview": "referral",
           # each story page lights the Updates item of the list it belongs to
           "update1": "updates", "mspjourney": "updates", "update2": "updates"}

# Every visible string in these blocks is a dictionary key (assets/i18n-strings.js)
# and the elements are written EMPTY, as on every keyed page: the dictionary is
# the only place page text lives, so a second English copy here could only drift.
# What is the same in every language -- the group's name, the bilingual pair in
# the middle, the stacked labels in the band -- is declared with data-i18n-skip.
MAST = '''<div class="topline">
  <div class="in">
    <span class="tl-l" data-i18n="mast.cluster"></span>
    <!-- i18n.js mounts the language switch into [data-i18n-toggle] when it
         finds one, instead of floating it top-right over the masthead. -->
    <span data-i18n-toggle class="langslot"></span>
  </div>
</div>
<header class="gov">
  <div class="in">
    <a class="id" href="{home}">
      <span data-mark="58"></span>
      <span style="min-width:0">
        <b data-i18n-skip>MHPSS Nepal</b>
        <span class="place" data-i18n="mast.place"></span>
      </span>
    </a>
    <div class="mid" data-i18n-skip>
      <b>Mental Health &amp; Psychosocial Support</b>
      <span>मानसिक स्वास्थ्य र मनोसामाजिक सहयोग</span>
    </div>
  </div>
</header>'''

# The demonstration band that stood above the masthead until 17 September
# 2026 is gone: the Ministry cleared the site to go live that day. What is
# still to be agreed is said where it applies -- a chip on the item itself --
# not in a red band over every page.

# 29 Nov 2026: the coordination hub and the field forms are for partners with
# access, not the public, so the masthead no longer carries their buttons; they
# stay in the footer's "Working tools" column on every page.

def top_block(key):
    out = []
    out.append(MAST.format(home="./"))
    # the band's labels already carry both languages, stacked
    out.append('<nav class="navband" aria-label="Sections of this site" data-i18n-skip>')
    out.append('  <div class="in">')
    for k, en, np, href in NAV:
        if k == 'contact':
            out.append('    <div class="nav-middle">')
        if k == 'learning':
            out.append('    </div>')
        classes = []
        if k == 'home':
            classes.append('nav-home')
        if k == 'learning':
            classes.append('nav-learning')
        active = k == BAND_ON.get(key, key)
        if active:
            classes.append('on')
        attrs = (' class="%s"' % ' '.join(classes)) if classes else ''
        if active:
            attrs += ' aria-current="page"'
        icon = ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
                '<path d="M12 5C8 2 4 3 2 4v15c3-2 7-2 10 0 3-2 7-2 10 0V4c-2-1-6-2-10 1Z"/>'
                '<path d="M12 5v14"/></svg>') if k == 'learning' else ''
        label = '<span class="nav-label"><b>%s</b><i>%s</i></span>' % (en, np) if icon else '<b>%s</b><i>%s</i>' % (en, np)
        out.append('    <a%s href="%s">%s%s</a>' % (attrs, href, icon, label))
    out.append('  </div>')
    out.append('</nav>')
    if key in REFKEYS:
        # The strip is white in both schemes, but page.css lifts --wh-tx for dark
        # mode, which left these links at 2.12:1 on the design pages
        # (tools/contrast-sweep.py, 16 Sep 2026). Pinned to the text-safe blue
        # on this strip only.
        out.append('<div class="jump ref" aria-label="How this system works" style="--wh-tx:#006996">')
        out.append('  <div class="in"><span class="lab" data-i18n="ref.strip"></span>')
        for k, href in REFERENCE:
            on = ' class="on" aria-current="page"' if k == key else ''
            out.append('    <a%s href="%s" data-i18n="ref.%s"></a>' % (on, href, k))
        out.append('  </div>')
        out.append('</div>')
    if key in JUMP:
        out.append('<div class="jump" aria-label="Sections of this page">')
        out.append('  <div class="in"><span class="lab" data-i18n="jump.label"></span>')
        for i, href in enumerate(JUMP[key]):
            out.append('    <a href="%s" data-i18n="jump.%s.%d"></a>' % (href, key, i + 1))
        out.append('  </div>')
        out.append('</div>')
    return "\n".join(out)

# ---------------------------------------------------------------- the footer
# One footer for the whole website, generated like the navigation, so a link
# cannot exist on four pages and not on the fifth. It carries no contact
# names: those belong on the Contact page, and are still to be confirmed.
FOOT = '''<footer class="gfoot">
  <div class="in">
    <div class="fid">
      <span data-mark="46" data-mark-mono></span>
      <span class="fid-t"><b data-i18n-skip>MHPSS Nepal</b><span data-i18n="mast.place"></span></span>
    </div>
    <div class="cols">
      <div><h4 data-i18n="foot.site"></h4>
        <p><a href="flood-response.html" data-i18n="foot.flood"></a><br>
        <a href="referral-directory.html" data-i18n="foot.referral"></a><br>
        <a href="resources.html" data-i18n="foot.resources"></a><br>
        <a href="contact-us.html" data-i18n="foot.contact"></a></p></div>
      <div><h4 data-i18n="foot.tools"></h4>
        <p><a href="form/" data-i18n="nav.forms"></a><br>
        <a href="form/cards.html" data-i18n="foot.cards"></a><br>
        <a href="hub/" data-i18n="mast.hub"></a></p></div>
    </div>
    <p><span data-i18n="foot.draft" data-i18n-html></span> <span data-i18n="foot.updated"></span> <span data-updated data-i18n-skip></span></p>
    <p data-i18n="foot.privacy"></p>
    <p data-i18n="foot.visits"></p>
  </div>
</footer>'''

# Story pages (the direction C design, live on the seven public pages since
# 29 Nov 2026 after the preview was approved) fold the
# three closing notices -- who and when, what the site holds, how visits are
# counted -- into ONE paragraph, so the footer stays short (29 Nov 2026). Same
# keys, same order; only the wrapping changes. Every other page keeps FOOT.
STORY_FOOT_KEYS = {"home", "contact", "flood", "iec", "referral", "resources", "updates", "update1", "mspjourney", "update2", "videos", "about"}

def foot_block(key):
    if key in STORY_FOOT_KEYS:
        one = ('    <p class="sv-notes"><span data-i18n="foot.draft" data-i18n-html></span> '
               '<span data-i18n="foot.updated"></span> <span data-updated data-i18n-skip></span>. '
               '<span data-i18n="foot.privacy"></span> <span data-i18n="foot.visits"></span></p>')
        # The site links repeated the band at the top, so story pages drop
        # them (29 Nov 2026): the footer carries only what the header does not
        # -- the quiet partner tools, a way back to the top, the notices.
        f = FOOT
        a = f.index('      <div><h4 data-i18n="foot.site"></h4>')
        b = f.index('      <div><h4 data-i18n="foot.tools"></h4>')
        f = f[:a] + f[b:].replace('      <div><h4 data-i18n="foot.tools"></h4>',
                                  '      <div class="sv-tools"><h4 data-i18n="foot.tools"></h4>', 1)
        f = f.replace('<a href="hub/" data-i18n="mast.hub"></a></p></div>\n    </div>',
                      '<a href="hub/" data-i18n="mast.hub"></a></p></div>\n'
                      '      <a class="sv-top" href="#" data-i18n="story.foot.top"></a>\n    </div>', 1)
        start = f.index('    <p><span data-i18n="foot.draft"')
        end = f.index('  </div>\n</footer>')
        return f[:start] + one + "\n" + f[end:]
    return FOOT

# ------------------------------------------------------------- the helplines
# The same three helplines stand on Flood Response and on the Service Directory.
# Typed twice, one copy would go stale the day a number changes, and a stale
# helpline number on a public MHPSS page is worse than none. So they are
# written once, here, and generated into both pages between
#   <!--NAV:help KEY--> ... <!--/NAV-->
# A number is listed only where the service itself prints it or gives it in
# writing, or where the Ministry prints it -- read on 16 Sep 2026, source beside
# each one. 1145 (National Women Commission, on its own site) and 1098 (Child
# Helpline Nepal, on the page of CWIN Nepal, which runs it) were added on
# 1 Oct 2026, once those pages had been read. The CMC-Nepal toll-free number
# was added on 1 Dec 2026 from CMC-Nepal's own written request (its focal
# point, to the coordination team); cmcnepal.org.np did not print it when read
# that day, and its card says so.
#
# 5 Dec 2026 (Adib Asrori): every number stays, and each card says whether the
# coordination team has confirmed it (CHECKED) or not yet. The coordination
# hub keeps its own rule (only confirmed numbers) for staff lists.
#
# 1 Dec 2026 (Adib Asrori): the cards were redrawn so the number reads as a
# button to call rather than a bare figure -- an icon for the kind of line,
# the number in a pill with a telephone mark, the description set ragged
# (justified text opened wide gaps in a narrow card), the source under a rule.
HELPLINES = [
    # (key, css, tel, shown number, official Nepali name or None, icon)
    ("1166", "lead", "1166",        "1166",          "आत्महत्या रोकथाम हेल्पलाइन सेवा", "heart"),
    ("tpo",  "",     "16600102005", "1660 010 2005", None,                              "talk"),
    ("cmc",  "",     "18105000402", "1810 500 0402", None,                              "talk"),
    ("1145", "",     "1145",        "1145",          "राष्ट्रिय महिला आयोग",             "shield"),
    ("1098", "",     "1098",        "1098",          None,                              "child"),
    ("1115", "",     "1115",        "1115",          None,                              "health"),
]

# Numbers the coordination team has confirmed. 1166: published by WHO Nepal and
# UN Nepal (National Suicide Prevention Helpline, Mental Hospital Lagankhel),
# the same basis as the hub's list. Add a key here once its number is confirmed.
CHECKED = {"1166"}

# Line icons, drawn for this site (24-unit grid, stroke only, no fill), so the
# cards carry no third-party artwork. aria-hidden: the kind label says it.
ICONS = {
    "heart":  '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
    "talk":   '<path d="M5 5.5h14v9.5H10l-5 4z"/><path d="M8.5 9.5h7M8.5 12h4.5"/>',
    "shield": '<path d="M12 3.5l7 2.8v5c0 4.3-2.9 7.6-7 9.2-4.1-1.6-7-4.9-7-9.2v-5z"/><path d="M9 12l2 2 4-4"/>',
    "child":  '<circle cx="12" cy="12" r="8"/><path d="M9 14.2c1.6 1.4 4.4 1.4 6 0"/><path d="M9.5 10h.01M14.5 10h.01"/>',
    "health": '<rect x="4" y="4" width="16" height="16" rx="4"/><path d="M12 8v8M8 12h8"/>',
}
PHONE = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 3.5l2.6.4 1.2 3.6-1.8 1.4'
         'a12 12 0 0 0 6.5 6.5l1.4-1.8 3.6 1.2.4 2.6c0 .9-.7 1.6-1.6 1.6A16.9 16.9 0 0 1 5 5.1'
         'c0-.9.7-1.6 1.6-1.6z"/></svg>')

def icon(name):
    return ('<span class="hlico" aria-hidden="true"><svg viewBox="0 0 24 24">%s</svg></span>'
            % ICONS[name])

def help_block(key):
    if key == "home":
        # 4 Dec 2026: the home page carries the first line only (the crisis
        # line) and sends the reader on to the full cards -- same data, so it
        # cannot disagree with them
        out = ['<ul class="hlmini hl-one">']
        for k, css, tel, shown, np, ic in HELPLINES[:1]:
            out.append('  <li%s><a class="num" href="tel:%s" data-i18n-skip>%s</a>'
                       '<span class="name" data-i18n="hl.%s.name"></span></li>'
                       % ((' class="%s"' % css) if css else "", tel, shown, k))
        out.append('</ul>')
        out.append('<p class="golinks"><a href="flood-response.html#helplines" data-i18n="hl.all"></a></p>')
        return "\n".join(out)
    # 2 Dec 2026 (Adib Asrori): compact cards -- icon, kind, the number as a
    # call button, name -- centred, with every number on one line across the
    # row. What each line is and where its number was read move to one
    # disclosure under the row, so the sources stay one tap away.
    out = ['<div class="hl">']
    for k, css, tel, shown, np, ic in HELPLINES:
        out.append('  <div class="hlc%s">' % ((" " + css) if css else ""))
        out.append('    <div class="hlhead">%s<span class="kind" data-i18n="hl.%s.kind"></span></div>' % (icon(ic), k))
        out.append('    <a class="num" href="tel:%s" data-i18n-skip><span class="ph">%s</span><span class="dg">%s</span></a>' % (tel, PHONE, shown))
        out.append('    <span class="name" data-i18n="hl.%s.name"></span>' % k)
        out.append('    <span class="hlchk %s" data-i18n="hl.chk.%s"></span>' % (("ok", "ok") if k in CHECKED else ("no", "no")))
        if np:
            out.append('    <span class="np" lang="ne" data-i18n-skip>%s</span>' % np)
        out.append('  </div>')
    out.append('</div>')
    out.append('<details class="hlsrc">')
    out.append('  <summary data-i18n="hl.src"></summary>')
    out.append('  <dl>')
    for k, css, tel, shown, np, ic in HELPLINES:
        out.append('    <div class="hlsrow"><dt><span data-i18n="hl.%s.name"></span> <a href="tel:%s" data-i18n-skip>%s</a></dt>' % (k, tel, shown))
        out.append('      <dd><p class="meta" data-i18n="hl.%s.meta"></p><p class="from" data-i18n="hl.%s.from" data-i18n-html></p></dd></div>' % (k, k))
    out.append('  </dl>')
    out.append('</details>')
    out.append('<p class="hlnote"><span data-i18n="hl.note"></span> <span data-i18n="hl.chk.note"></span></p>')
    return "\n".join(out)

# ------------------------------------------------------------------- machinery
MARK = re.compile(r'<!--NAV:(top|foot|help) ([a-z0-9]+)-->.*?<!--/NAV-->', re.S)

def pages():
    found = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in (".git", "tools", "node_modules")]
        for fn in sorted(filenames):
            if not fn.endswith(".html"):
                continue
            p = os.path.join(dirpath, fn)
            s = open(p, encoding="utf-8").read()
            if MARK.search(s):
                found.append((os.path.relpath(p, ROOT), s))
    return found

def render(kind, key):
    if kind == "top":
        return top_block(key)
    if kind == "foot":
        return foot_block(key)
    if kind == "help":
        return help_block(key)
    raise ValueError("no navigation of kind %r" % kind)

def band_words():
    path = os.path.join(ROOT, "assets", "i18n-strings.js")
    strings = open(path, encoding="utf-8").read()
    ne_at = strings.index("\n  ne: {")
    out = []
    for k, en, np, href in NAV:
        for lang, want, block in (("en", en, strings[:ne_at]), ("ne", np, strings[ne_at:])):
            m = re.search(r'\n\s*"nav\.band\.%s"\s*:\s*"((?:[^"\\]|\\.)*)"' % re.escape(k), block)
            got = json.loads('"%s"' % m.group(1)) if m else None
            if got != want:
                out.append("nav.band.%s [%s]  dictionary: %s   nav.py: %s"
                           % (k, lang, "missing" if got is None else got, want))
    return out

def run(apply_it):
    rows, bad = [], 0
    for rel, s in pages():
        def sub(m):
            kind, key = m.group(1), m.group(2)
            return '<!--NAV:%s %s-->\n%s\n<!--/NAV-->' % (kind, key, render(kind, key))
        new = MARK.sub(sub, s)
        m = MARK.search(s)
        kind, key = m.group(1), m.group(2)
        same = (new == s)
        rows.append((rel, kind, key, same))
        if not same:
            bad += 1
            if apply_it:
                open(os.path.join(ROOT, rel), "w", encoding="utf-8").write(new)
    print("MHPSS Nepal -- navigation")
    for rel, kind, key, same in rows:
        print("  %-26s %-5s %-12s %s" % (rel, kind, key,
              "ok" if same else ("rewritten" if apply_it else "DIFFERS")))
    if not rows:
        print("\n  No page carries a NAV marker. Nothing is generated, so nothing is")
        print("  guaranteed: add the markers or remove this gate.")
        return 1
    # Every page in the band must exist and carry both the band and the footer.
    # A nav item that points at a missing page, or a public page with no footer,
    # is the kind of hole nobody sees until a reader falls into it.
    missing = []
    for k, en, np, href in NAV:
        rel = "index.html" if href == "./" else href
        if rel.endswith("/"):
            rel += "index.html"
        path = os.path.join(ROOT, rel)
        if not os.path.exists(path):
            missing.append("%s -> %s does not exist" % (en, rel))
            continue
        txt = open(path, encoding="utf-8").read()
        if k == "learning":
            # Isolated learning shell uses ../ root links and its own keyed UI.
            # Keep its boundary explicit instead of injecting root-relative NAV.
            if 'href="../index.html"' not in txt or '<footer' not in txt:
                missing.append("learn/index.html needs its home link and footer")
            continue
        for kind in ("top", "foot"):
            if "<!--NAV:%s %s-->" % (kind, k) not in txt:
                missing.append("%s carries no <!--NAV:%s %s--> marker" % (rel, kind, k))
    if missing:
        print("\n  INCOMPLETE -- the website band points at pages that are not whole:")
        for m in missing:
            print("    " + m)
        return 1
    # The band carries both languages at once, so its labels are written here
    # and not looked up at runtime. The words a Nepali speaker checks, though,
    # live in the dictionary and the translation worksheet, as nav.band.<key>.
    # The two must say the same thing: a label corrected in the worksheet and
    # not here would never reach the band, on every page of the site.
    words = band_words()
    if words:
        print("\n  WORDS DRIFTED -- the band and assets/i18n-strings.js disagree:")
        for w in words:
            print("    " + w)
        print("  Make NAV above say what the dictionary says, then run: tools/nav.py apply")
        return 1
    if apply_it:
        print("\n  %d page(s) rewritten from tools/nav.py." % bad)
        return 0
    if bad:
        print("\n  DRIFTED -- %d page(s) carry navigation that tools/nav.py did not"
              " write.\n  Run: tools/nav.py apply" % bad)
        return 1
    print("\n  True: every page's navigation is the one written in tools/nav.py.")
    return 0

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "check"
    sys.exit(run(mode == "apply"))
