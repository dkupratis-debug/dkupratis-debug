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
HEADER_IMAGES = (
    "assets/profile-typing.svg",
)
RAIL_SCENES = (
    "assets/sunset-run.svg",
    "assets/sunset-run-mobile.svg",
    "assets/durango-motion.webp",
    "assets/durango-still.webp",
    "assets/colorado-rail-arrival.webp",
    "assets/colorado-rail-still.webp",
    "assets/switcher.svg",
    "assets/dispatch-profile-motion.webp",
    "assets/dispatch-profile-still.webp",
    "assets/durango-defense-motion.webp",
    "assets/durango-defense-still.webp",
    "assets/durango-express.svg",
    "assets/fox-workbench-motion.webp",
    "assets/fox-workbench-still.webp",
)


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
                "## Featured projects",
                "## Tech stack",
                "## Experience",
                "## Writing",
                "## Contact",
            ],
        )
        self.assertNotIn("## What changed?", README)
        self.assertNotIn("Which three checkout tests disappeared?", README)
        top = README.split("## Featured projects", 1)[0]
        self.assertIn("Dave Kupratis", top)
        self.assertIn("open to software engineering roles", top)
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

    def test_one_visible_animation_and_collapsed_railroad_scenes(self):
        top = README.split("## Featured projects", 1)[0]
        for image in HEADER_IMAGES:
            self.assertEqual(README.count(image), 1)
            self.assertIn(image, top)
        railroad = re.search(
            r"<details>\s*<summary>Railroad artwork</summary>(.*?)</details>\s*\Z",
            README,
            re.S,
        )
        self.assertIsNotNone(railroad)
        before = README[: railroad.start()]
        self.assertEqual(README.count("<details>"), 2)
        self.assertEqual(README.count("<summary>Railroad artwork</summary>"), 1)
        for scene in RAIL_SCENES:
            self.assertNotIn(scene, before)
            self.assertEqual(railroad.group(1).count(scene), 1)

    def test_relative_images_and_local_links_exist(self):
        page = Resources()
        page.feed(README)
        page.close()
        self.assertGreaterEqual(len(page.images), len(HEADER_IMAGES))
        seen = set()
        for src, alt in page.images:
            self.assertTrue(alt and alt.strip(), src)
            self.assertFalse(urlsplit(src).scheme, src)
            seen.add(src)
        self.assertEqual(len(seen), len(page.images))
        for url in page.urls:
            path = local_path(url)
            if path is None:
                continue
            self.assertTrue(path.is_relative_to(ROOT), url)
            self.assertTrue(path.is_file(), url)


if __name__ == "__main__":
    unittest.main()
