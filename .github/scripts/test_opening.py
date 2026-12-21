"""Check the first profile actions, including when the banner cannot load."""
from pathlib import Path
import re
import unittest


TEXT = (Path(__file__).resolve().parents[2] / "README.md").read_text(encoding="utf-8")
OPENING = TEXT.split("## Featured projects", 1)[0]
LAB = "https://dkupratis-debug.github.io/labs/ci-coverage/"
PROFILE = "https://github.com/dkupratis-debug"


class ProfileOpening(unittest.TestCase):
    def test_visible_checkout_link_matches_the_illustration(self):
        banner, caption = OPENING.split("</picture>", 1)
        self.assertIn(f'href="{LAB}"', banner)
        self.assertIn('src="assets/sunset-run.svg"', banner)
        # The text link must be separate from the image and precede the other choices.
        caption = caption.split("</a>", 1)[1].split("### Software engineer", 1)[0]
        links = re.findall(r'<a href="([^"]+)">([^<]+)</a>', caption)
        self.assertEqual(len(links), 1)
        destination, label = links[0]
        self.assertEqual(destination, LAB)
        self.assertIn("checkout tests", label.lower())
        self.assertLess(caption.index(label), caption.index(f"**Follow** on [my profile]({PROFILE})"))

    def test_walkthrough_distinguishes_test_ids_from_test_execution(self):
        case = TEXT.split("\n## Project walkthroughs\n", 1)[1].split("\n## ", 1)[0]
        self.assertIn(f"]({LAB})", case)
        self.assertIn("test-ID membership", case)
        self.assertIn("simulations do not rerun tests", case)
        self.assertIn("Detailed cases live on the website", case)

    def test_retired_section_bookmarks_keep_nonvisual_destinations(self):
        aliases = {
            "Featured projects": ("ticket-triage-service", "invoice-reconciliation", "status-monitor"),
            "More projects": ("from-symptom-to-a-test", "ci-regression-report"),
            "Developer stack": ("tech-stack",),
            "Railroad artwork": ("railroad-scenes",),
        }
        for heading, names in aliases.items():
            before = TEXT.split("## " + heading, 1)[0]
            for name in names:
                anchor = f'<a name="{name}"></a>'
                self.assertEqual(TEXT.count(anchor), 1)
                self.assertIn(anchor, before[-250:])

    def test_guide_keeps_the_section_shortcuts_and_case_links(self):
        self.assertIn("](#profile-guide)", OPENING)
        guide = TEXT.split("\n## Profile guide\n", 1)[1].split("\n## ", 1)[0]
        sections = re.findall(r"\]\(#([^)]+)\)", guide)
        for title in re.findall(r"^## (.+)$", TEXT, re.M):
            if title != "Profile guide":
                self.assertIn(title.lower().rstrip("?").replace(" ", "-"), sections)
        self.assertEqual(len(sections), len(set(sections)))
        for slug in ("recorded-demos", "railroad-artwork"):
            self.assertIn(slug, sections)
        for case in ("tests", "outage", "access"):
            self.assertIn(f"](https://dkupratis-debug.github.io/#case-{case})", guide)
