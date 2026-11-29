"""Public website Nepali re-tested against the proofreading lessons (29 Nov 2026).

The machine-translation notice is off on the website (assets/i18n.js, SHOW_MT_NOTICE, since
7 Oct 2026), so every machine-drafted Nepali string on the public pages is shown as it is. Owner
decision, 29 Nov 2026: those strings are re-tested with tools/nepali-lessons-check.py (rules from
the CMC-Nepal reviewer's proofreading round of 20-21 Nov 2026 and the IEC Chapter 1 SAFETY rows of
15 Nov 2026) and must report 0 blocking. learn/ and the PFA pages are not part of this check."""
import subprocess, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent


class NepaliLessons(unittest.TestCase):
    def test_public_pages_pass_the_lessons_check(self):
        r = subprocess.run([sys.executable, str(ROOT / "tools/nepali-lessons-check.py"),
                            "--strings", str(ROOT / "assets/i18n-strings.js"),
                            "--keys", str(ROOT / "tools/nepali-live-keys.txt")], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout[-2000:])
        self.assertIn("· 0 blocking", r.stdout)

    def test_terms_settled_on_29_november(self):
        s = (ROOT / "assets/i18n-strings.js").read_text(encoding="utf-8")
        ne = s[s.find("\n  ne:"):]
        for bad in ("क्षेत्रीय फारम", "हस्तमैथुन", "खानीमा"):
            self.assertNotIn(bad, ne)


if __name__ == "__main__":
    unittest.main()
