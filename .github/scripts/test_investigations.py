"""Key profile links, follow options and local images stay valid."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import re
import unittest


ROOT = Path(__file__).resolve().parents[2]
README = (ROOT / "README.md").read_text(encoding="utf-8")
SITE = "https://dkupratis-debug.github.io/"
LINKEDIN = "https://www.linkedin.com/in/davidkupratis"
NOTES = SITE + "dave/"
RSS = NOTES + "feed.xml"
BANNER = (
    "assets/sunset-run.svg",
    "assets/sunset-run-mobile.svg",
)
REPLAYS = (
    "assets/ticket-triage-featured-replay.gif",
    "assets/invoice-reconciliation-replay.gif",
    "assets/status-window.svg",
    "assets/status-monitor-replay.gif",
)
GALLERY = (
    "assets/durango-motion.webp",
    "assets/colorado-rail-arrival.webp",
    "assets/switcher.svg",
    "assets/dispatch-profile-motion.webp",
    "assets/durango-defense-motion.webp",
    "assets/durango-express.svg",
)
BOTTOM = "assets/fox-workbench-motion.webp"


class Resources(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []
        self.images = []
        self.details_depth = 0
        self.visible_images = []
        self.open_disclosures = 0

    def handle_starttag(self, tag, attrs):
        fields = dict(attrs)
        if tag == "details":
            self.details_depth += 1
            self.open_disclosures += "open" in fields
        if tag == "img":
            if not self.details_depth:
                self.visible_images.append(fields.get("src", ""))
            self.images.append((fields.get("src", ""), fields.get("alt")))
            self.urls.append(fields.get("src", ""))
        for name in ("href", "src"):
            if name in fields and fields[name]:
                self.urls.append(fields[name])
        if fields.get("srcset"):
            for item in fields["srcset"].split(","):
                url = item.strip().split(" ")[0]
                if url:
                    self.urls.append(url)

    def handle_endtag(self, tag):
        if tag == "details":
            self.details_depth -= 1


def local_path(url):
    ref = urlsplit(url)
    if not url or ref.scheme or ref.netloc or not ref.path:
        return None
    return (ROOT / unquote(ref.path)).resolve()


class ProfileNavigationTests(unittest.TestCase):
    def test_headline_then_featured_projects(self):
        headings = re.findall(r"^#{2,3} .+$", README, re.M)
        for heading in (
            "### Software engineer · Python, TypeScript, APIs and QA automation",
            "## Featured projects",
            "## What changed?",
            "## Developer stack",
            "## Engineering journal",
            "## Defensive security",
            "## Dispatch Board",
            "## Experience",
            "## More projects",
            "## Railroad artwork",
            "## Contact",
        ):
            self.assertIn(heading, headings)
        self.assertLess(headings.index("### Software engineer · Python, TypeScript, APIs and QA automation"), headings.index("## Featured projects"))
        self.assertLess(headings.index("## Featured projects"), headings.index("## What changed?"))
        puzzle = README.split("## What changed?", 1)[1].split("## Developer stack", 1)[0]
        self.assertIn("Recorded Chromium runs and fictional cases", puzzle)
        self.assertIn("Missing checkout tests", puzzle)
        self.assertIn("https://dkupratis-debug.github.io/software-engineer/", puzzle)
        self.assertIn("https://dkupratis-debug.github.io/qa-automation/", puzzle)
        self.assertIn("https://dkupratis-debug.github.io/support-engineer/", puzzle)
        self.assertIn("https://dkupratis-debug.github.io/cybersecurity/", puzzle)
        top = README.split("## Featured projects", 1)[0]
        self.assertIn("Dave Kupratis", top)
        self.assertIn("20+ years in IT", top)
        self.assertLess(README.index("### Software engineer"), README.index("## Featured projects"))
        self.assertLess(README.index("## Featured projects"), README.index("<details>"))

    def test_site_and_linkedin_at_top_and_bottom(self):
        top = README.split("## Featured projects", 1)[0]
        contact = README.split("## Contact", 1)[1].split("<details>", 1)[0]
        for url in (SITE, LINKEDIN):
            self.assertIn(url, top)
            self.assertIn(url, contact)
        self.assertIn("assets/david-kupratis-project-brief.pdf", top)
        self.assertIn(SITE + "journal/", top)

    def test_follow_notes_and_rss(self):
        contact = README.split("## Contact", 1)[1].split("<details>", 1)[0]
        self.assertEqual(README.count("**Follow**"), 1)
        self.assertIn("(" + NOTES + ")", contact)
        self.assertIn("(" + RSS + ")", contact)

    def test_unique_animations_are_optional_and_keep_their_disclosures(self):
        banner, _, after_banner = README.partition("### Software engineer")
        for image in BANNER:
            self.assertIn(image, banner)
        page = Resources()
        page.feed(README)
        page.close()
        self.assertEqual(page.details_depth, 0)
        self.assertEqual(page.open_disclosures, 0)
        self.assertEqual([src for src in page.visible_images if not src.startswith("assets/stack/")], [BANNER[0]])
        self.assertEqual(len(page.images), len({src for src, _ in page.images}))
        for image in REPLAYS + GALLERY + (BOTTOM, "assets/profile-typing.svg"):
            self.assertIn(image, README)
        for summary in (
            "See the three homepage findings and replay the test comparison",
            "Watch the dashboard replay",
            "Watch the invoice review",
            "Watch a restore check, an access review and a log spike",
            "More defensive tools",
            "Show more repositories",
            "Ride the Durango line through a ticket review",
            "View the Colorado locomotive scene and center-cab blueprint",
            "Watch the dispatch studio animation",
        ):
            self.assertEqual(README.count(f"<summary>{summary}</summary>"), 1)
        typing = (ROOT / "assets/profile-typing.svg").read_text(encoding="utf-8")
        self.assertIn('repeatCount="indefinite"', typing)
        self.assertIn("animation: blink 1.1s steps(1, end) infinite", typing)
        self.assertNotIn("prefers-reduced-motion", typing)

    def test_relative_images_and_local_links_exist(self):
        page = Resources()
        page.feed(README)
        page.close()
        self.assertGreaterEqual(len(page.images), len(BANNER) + len(REPLAYS) + len(GALLERY))
        for src, alt in page.images:
            self.assertTrue(alt and alt.strip(), src)
            self.assertFalse(urlsplit(src).scheme, src)
        for url in page.urls:
            path = local_path(url)
            if path is None:
                continue
            self.assertTrue(path.is_relative_to(ROOT), url)
            self.assertTrue(path.is_file(), url)


if __name__ == "__main__":
    unittest.main()
