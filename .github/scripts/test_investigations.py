"""Keep preview links, language icons and follow options visible on the profile."""
from pathlib import Path
import unittest


README = (Path(__file__).resolve().parents[2] / "README.md").read_text(encoding="utf-8")
INTRO, _, FINDINGS = README.partition("## What changed?")
SITE = "https://dkupratis-debug.github.io/"


class ProfileNavigationTests(unittest.TestCase):
    def test_each_question_has_a_direct_link_and_matching_result(self):
        for key in ("tests", "outage", "access"):
            with self.subTest(case=key):
                question = SITE + "#case-" + key
                self.assertIn(f'href="{question}"', INTRO)
                self.assertIn(f"({question}/result)", FINDINGS)

    def test_public_walkthrough_links(self):
        self.assertIn(f"({SITE}about-david-kupratis/)", INTRO)
        for slug in ("software-engineer", "qa-automation", "support-engineer", "cybersecurity"):
            self.assertIn(f"({SITE}{slug}/)", FINDINGS)

    def test_blog_and_role_links(self):
        self.assertIn(f'href="{SITE}journal/"', INTRO)
        for slug in ("missing-tests", "uptime-gaps", "windows-log-rotation"):
            self.assertIn(f"({SITE}journal/{slug}/)", FINDINGS)
        for role in ("software", "qa", "support", "security"):
            self.assertIn(f"({SITE}#role-{role})", FINDINGS)

    def test_languages_and_follow_options_stay_in_the_intro(self):
        for icon in ("python", "typescript", "javascript", "sql"):
            self.assertIn(f'src="assets/stack/{icon}.svg"', INTRO)
        self.assertIn("**Follow**", INTRO)
        self.assertIn(f"({SITE}dave/)", INTRO)
        self.assertIn(f"({SITE}dave/feed.xml)", INTRO)


if __name__ == "__main__":
    unittest.main()
