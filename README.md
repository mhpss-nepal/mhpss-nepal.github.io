# MHPSS Nepal — public website

The public website for mental health and psychosocial support (MHPSS) in the
Rasuwa–Bhotekoshi flood response, Nepal: helplines, where to find a service, the
declared affected area, the Ministry's MHPSS figures from its situation reports,
resources, and a way to make contact. It is written for affected people and field
partners.

**→ [mhpss-nepal.github.io](https://mhpss-nepal.github.io/)**

Updated 1 October 2026. A working draft, for discussion with the WHO Nepal mental
health team and the स्वास्थ्य तथा खाद्य स्वच्छता मन्त्रालय / Ministry of Health and
Food Safety. **Not yet agreed by the contributing organisations.**

---

## One site, three repositories

Since 17 September 2026 the site is served from three repositories of the
`mhpss-nepal` organisation, each at its own path on the same address:

| Repository | Served at | What it holds |
|---|---|---|
| **`mhpss-nepal.github.io`** — this one | [`/`](https://mhpss-nepal.github.io/) | the public website (Layer 3) |
| `hub` | [`/hub/`](https://mhpss-nepal.github.io/hub/) | the coordination hub (Layer 2) and the shared code the hub and the forms load |
| `form` | [`/form/`](https://mhpss-nepal.github.io/form/) | the field forms and the printable QR card sheet (Layer 1) |

This repository registers no service worker and loads no file from `/hub/`. Its
`assets/` holds its own `site.css`, `page.css`, `public-read.js`,
`referral-facilities.js` and `referral-find.js`, and copies of the shared files as
they were when the hub and the forms moved out (`design.css`, `app.css`, `codes.js`,
`i18n.js`, `i18n-strings.js`, `icons.js`, `mark.js`, `brand.*`, `fb-config.js`).

## The pages

| Page | What it is |
|---|---|
| [`index.html`](index.html) | **Home** — what the website is for, who takes part (by category, to be confirmed), what it supports (the helplines are on the Service Directory) |
| [`flood-response.html`](flood-response.html) | **Flood Response** — the event as its sources state it, the Ministry's MHPSS figures from its situation reports, helplines, field tools, programme guidance (none yet), and how the figures are read (IASC pyramid, counting rules) |
| [`iec.html`](iec.html) | **IEC** — (1) five materials from the National Health Education, Information and Communication Centre (NHEICC), shown as pictures and offered as print files in [`assets/iec/`](assets/iec/); the files are the Centre's own, with the designers' names removed from the PDF metadata. Additional CMC-shared posters, original Drive-linked training/reference publications, and related source-file variants are catalogued in a third section. Only reviewed selections are publicly linked; this does not clear every source-folder file. (2) Since 22 October 2026, eight materials from the Centre for Mental Health and Counselling – Nepal (CMC-Nepal), grouped by topic, in `assets/iec/iec-cmc-*`; shared by CMC-Nepal on 17 October 2026 for use in their original form with credit, so these files are byte-identical to what CMC-Nepal sent (nothing re-saved, metadata untouched) and each preview is an unaltered render of page 1. Adaptations need CMC-Nepal's written permission |
| [`videos.html`](videos.html) | **Videos** — since 1 December 2026: videos in Nepali first (NHEICC, WHO Nepal, TPO Nepal, TPO Alliance), then in English (WHO, Phoenix Australia). The WHO mhGAP-IG base course module videos are not listed: their dialogue is in Arabic. Thumbnails sit in [`assets/videos/`](assets/videos/); nothing loads from YouTube until a video is played ([`assets/video-embed.js`](assets/video-embed.js), youtube-nocookie.com) |
| [`referral-directory.html`](referral-directory.html) | **Service Directory** (MHPSS Service Directory; address kept since the rename of 3 Dec 2026) — helplines; *Find a service* by service, provider, place and way of reaching it, on a map; the declared affected area; staff deployed by district |
| [`updates.html`](updates.html) · [`updates-issue-1.html`](updates-issue-1.html) | **Updates** — since 30 November 2026, the issues of *MHPSS Nepal Update*, the regular update for the organisations in MHPSS coordination convened by EDCD with WHO Country Office Nepal: a list page, and one page per story (the page is the newsletter; no PDF is offered), photos in [`assets/updates/`](assets/updates/); the newest issue opens Latest activities on the home page. Issue 1 covers the MHPSS Review Workshop of 24 November 2026. No frequency is stated publicly; photographs showing participants' faces wait for consent (locked by `tests/updates-area.test.py`) |
| [`resources.html`](resources.html) · [`contact-us.html`](contact-us.html) | **Resources · Contact** — sourced items only, including Nepal's national strategy, referral guideline and training curriculum, and (since 16 October 2026) five items from the MHPSS.net group for this response — the briefing kit, the Protection Cluster's psychosocial support guideline (2077 BS), WHO's *Doing What Matters* in Nepali, CMC-Nepal and CBM's note on children with disabilities, and Leichner et al. (2021) — with a link to the group itself; each cover is page 1 of the document; one contact for coordination, name to be confirmed, and the contributing organisations |
| [`architecture.html`](architecture.html) · [`method.html`](method.html) · [`access-explained.html`](access-explained.html) · [`layer3.html`](layer3.html) | **How this system works** — the architecture, the governance position, the data model and who can see what; not linked from the site since 7 October 2026: they describe the register as it stood before it moved to SORMAS, and stay at their addresses as a record |

## Where the content comes from

- **The public site reads nothing from the old register.** The response summary and the
  partner directory, which read `public_stats` in the Firestore project, were taken off
  on 7 October 2026: the register moved to SORMAS and nothing will be published there
  again. `assets/public-read.js` and `assets/fb-config.js` stay in the repository but no
  page loads them.
- **The Ministry's MHPSS figures** on Flood Response come from
  [`assets/heoc-series.js`](assets/heoc-series.js): one row per Situation Report on
  the Health Sector Response (Health Emergency Operation Centre), each number as
  printed in that report. Services and people are different units and are never
  drawn together.
- **Hospitals and helplines in *Find a service*** come from
  [`assets/referral-facilities.js`](assets/referral-facilities.js): every listing
  quotes the hospital's or the service's own website, with the page and the date it
  was read. It covers the district and provincial hospitals of the districts on the
  map and five referral hospitals in Kathmandu and Lalitpur; private hospitals and
  clinics are not listed. A listing does not mean a service is open today.
- **The map** draws the palikas the Government declared disaster crisis areas, on
  OCHA COD-AB Nepal v02 boundaries (Survey Department of Nepal, UN RCO Nepal; HDX
  dataset `cod-ab-npl`, CC BY-IGO), generated by [`tools/map-build.py`](tools/map-build.py).
  Counts are shown by palika or by district, never as a point.

**No personal data, and none is to be added.** The site lists services, never
people. No names, telephone numbers or email addresses of service users or of staff
appear in this repository, in any branch, however briefly.

**No unpublished operational figures.** The measured defect counts, partner reach
figures and duplication analysis of the current reporting workbook live in the data
inventory shared privately with WHO and the Ministry. They are deliberately
absent here: they are unpublished figures attributed to named partners, and they are
not ours to publish.

## Checks before every deploy

Each of these has been made to fail on purpose.

| Check | Refuses |
|---|---|
| `python3 tools/nav.py check` | a page whose navigation, footer or helplines block differs from what the generator writes |
| `python3 tools/updates.py check` | an issue of MHPSS Nepal Update missing from the home card, the Updates list or a pager, or an issue whose page, photo or text is missing (how to add an issue: `assets/updates/README.md`) |
| `python3 tools/map-build.py check` | a map or list that does not draw exactly the declared palikas; a hospital listing whose tag has no quotation, a quotation or number with no source, a place the map does not draw, or anything that reads as a person's name |
| `python3 tools/i18n-check.py` | English on a keyed page with no key, or a key with no Nepali on an enforced page |
| `python3 tools/text-setting-check.py` | running text that is not justified, or that is hyphenated |
| `python3 tools/contrast-check.py` | a colour token that does not clear WCAG AA on its own surface |
| `tools/justify-sweep.py` · `tools/contrast-sweep.py` | the same two rules measured in a browser on every page: justification at two widths, contrast in light and dark (these need Playwright) |

## Running it locally

No build step. Serve the folder and open it:

```bash
python3 -m http.server 8080
```

The generated parts are committed. After changing the tables they come from, run
`python3 tools/nav.py apply` (navigation, footer, helplines),
`python3 tools/map-build.py build <npl_admin3.geojson>` (the map; needs mapshaper).

## Language

Pages carry an English and Nepali switch. Nepali comes from a translator: where a
Nepali string is still awaited the English shows, and clinical wording stays in English.
Machine drafts are no longer announced by a notice on each Nepali page (withdrawn on
7 October 2026); their state is stated on `method.html`, and `mountNotice()` in
`assets/i18n.js` can switch the notice back on. `python3 tools/i18n-check.py
--worksheet` writes the worksheet for the translator.

## Known gaps

Stated rather than smoothed over.

- **Hospital websites.** Dhading, Damauli and Madhyabindu could not be opened on
  17 September 2026; Civil Service Hospital and Bharatpur Hospital pages naming a
  psychiatry service had moved by 1 October 2026. None of them is listed until
  its own pages can be read again.
- **Situation reports #23, #25, #27 and #29** are listed by the Ministry's dashboard
  but their files could not be opened; the figures join the reports that could.
- **No accessibility audit** has been run beyond the contrast checks above and
  keyboard checks of *Find a service*.
- **Most text is not yet in Nepali.**

## Attribution

Colours from the Health Cluster's Visual Identity Guidelines (Pantone 299 C and
Neutral Black C), read on 16 September 2026; the IASC pyramid uses the WHO blue
family.

**Logos.** The WHO Country Office Nepal lockup ("World Health Organization ·
Nepal") and the current emblem of Nepal appear only on the Contact page, among
the contributing organisations, with the use approved for this page. The generic
global WHO emblem is not used. The mark in the masthead is an original one.
Institutional naming verified against `mohp.gov.np` and `edcd.gov.np` — स्वास्थ्य
तथा खाद्य स्वच्छता मन्त्रालय / Ministry of Health and Food Safety.
