# MHPSS Nepal Update — how an issue goes on the website

The update is read as a web page: one page per issue, and that page is the
newsletter (decided 30 Nov 2026). No PDF is offered on the site.

`tools/updates.py` holds the list of issues (`ISSUES`, newest first) and writes
the three places that show them:

| Where | What appears |
|---|---|
| Home page, "Latest activities" | the newest issue as the first card; the whole card opens its page |
| `updates.html` | the newest issue large, then every earlier issue as a small card, by year |
| each issue page | links to the previous and the next issue |

## Adding issue *n*

1. Copy the newest issue page to `updates-issue-<n>.html`. Write the story as
   dictionary keys `u<n>.*` in `assets/i18n-strings.js` (English first; Nepali
   drafts must pass `tools/nepali-lessons-check.py` before they go live).
2. Add `upd.i<n>.tag`, `.label`, `.when`, `.title` and `.text` to the dictionary.
3. Put the photos in `assets/updates/issue-<n>/` (no participant's face until
   consent is confirmed; under 400 KB each; no EXIF).
4. Add the issue at the **top** of `ISSUES` in `tools/updates.py`, and give the
   new page the marker `<!--UPD:pager <n>--><!--/UPD-->`. In `tools/nav.py`, add
   `update<n>` to `BAND_ON` (lighting Updates) and `STORY_FOOT_KEYS`.
5. Run `python3 tools/updates.py apply` and `python3 tools/nav.py apply`, then
   the checks in the repository README, and add the page to `tools/i18n-pages.txt`.

Nothing else is edited by hand: the home card, the list and the pagers follow.
