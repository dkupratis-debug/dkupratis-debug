"""Key profile links, follow options and local images stay valid."""
from collections import Counter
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

    def handle_starttag(self, tag, attrs):
        fields = dict(attrs)
        if tag == "img":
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


def local_path(url):
    ref = urlsplit(url)
    if not url or ref.scheme or ref.netloc or not ref.path:
        return None
    return (ROOT / unquote(ref.path)).resolve()


class ProfileNavigationTests(unittest.TestCase):
    def test_headline_then_featured_projects(self):
        headings = re.findall(r"^#{2,3} .+$", README, re.M)
        self.assertEqual(
            headings,
            [
                "### Software engineer · Python, TypeScript, APIs and QA automation",
                "## What changed?",
                "## Featured projects",
                "## Tech stack",
                "## Experience",
                "## Writing",
                "## Contact",
            ],
        )
        puzzle = README.split("## What changed?", 1)[1].split("## Featured projects", 1)[0]
        self.assertIn("| Read a walkthrough | Try a demo | Verify the result |", puzzle)
        self.assertIn("Which three checkout tests disappeared?", puzzle)
        self.assertIn("https://dkupratis-debug.github.io/software-engineer/", puzzle)
        self.assertIn("https://dkupratis-debug.github.io/qa-automation/", puzzle)
        self.assertIn("https://dkupratis-debug.github.io/support-engineer/", puzzle)
        self.assertIn("https://dkupratis-debug.github.io/cybersecurity/", puzzle)
        top = README.split("## Featured projects", 1)[0]
        self.assertIn("Dave Kupratis", top)
        self.assertIn("open to software engineering roles", top)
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
        self.assertIn("**Follow**", contact)
        self.assertIn("(" + NOTES + ")", contact)
        self.assertIn("(" + RSS + ")", contact)

    def test_animations_are_visible(self):
        banner, _, after_banner = README.partition("### Software engineer")
        for image in BANNER:
            self.assertEqual(README.count(image), 1)
            self.assertIn(image, banner)
        intro = after_banner.split("## Featured projects", 1)[0]
        self.assertEqual(README.count("assets/profile-typing.svg"), 1)
        self.assertIn("assets/profile-typing.svg", intro)
        featured = README.split("## Featured projects", 1)[1].split("## Tech stack", 1)[0]
        for image in REPLAYS + GALLERY:
            self.assertEqual(README.count(image), 1)
            self.assertIn(image, featured)
        details = re.search(r"<details>(.*?)</details>", README, re.S)
        self.assertIsNotNone(details)
        self.assertEqual(README.count("<details>"), 1)
        self.assertIn("Defensive security tools", details.group(0))
        self.assertNotIn("<summary>Railroad artwork</summary>", README)
        hidden = details.group(1)
        for image in BANNER + REPLAYS + GALLERY + ("assets/profile-typing.svg", BOTTOM):
            self.assertNotIn(image, hidden)
        contact = README.split("## Contact", 1)[1]
        self.assertIn(BOTTOM, contact)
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
        counts = Counter(src for src, _ in page.images)
        self.assertEqual(
            {src: n for src, n in counts.items() if n != 1},
            {
                "assets/stack/python.svg": 2,
                "assets/stack/typescript.svg": 2,
                "assets/stack/javascript.svg": 2,
                "assets/stack/sql.svg": 2,
            },
        )
        for url in page.urls:
            path = local_path(url)
            if path is None:
                continue
            self.assertTrue(path.is_relative_to(ROOT), url)
            self.assertTrue(path.is_file(), url)


if __name__ == "__main__":
    unittest.main()
