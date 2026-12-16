"""The portfolio shows one labeled row of local technology icons."""
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
ON_DISK = set("python typescript javascript sql html5 css3 react fastapi flask "
              "postgresql sqlalchemy pytest playwright githubactions docker linux".split())
DISPLAYED = [
    "python", "typescript", "javascript", "sql", "fastapi", "flask", "react",
    "postgresql", "sqlalchemy", "pytest", "playwright", "githubactions",
    "docker", "linux",
]


class StackIcons(HTMLParser):
    def __init__(self):
        super().__init__()
        self.items = []

    def handle_starttag(self, tag, attrs):
        fields = dict(attrs)
        if tag == "img" and "assets/stack/" in fields.get("src", ""):
            self.items.append((fields["src"], fields.get("alt"), fields.get("title")))


class StackTests(unittest.TestCase):
    def test_language_icons_appear_once(self):
        page = (ROOT / "README.md").read_text(encoding="utf-8")
        before, section = page.split("## Tech stack", 1)
        section, after = section.split("\n## ", 1)
        self.assertNotIn("assets/stack/", before)
        self.assertNotIn("assets/stack/", after)
        icons = StackIcons()
        icons.feed(section)
        icons.close()
        ids = [Path(src).stem for src, _, _ in icons.items]
        self.assertEqual(ids, DISPLAYED)
        self.assertEqual(len(ids), len(set(ids)))
        for src, alt, title in icons.items:
            self.assertEqual(src, "assets/stack/" + Path(src).stem + ".svg")
            self.assertTrue(alt and alt.strip())
            self.assertTrue(title and title.strip())

    def test_icons_are_static_and_self_contained(self):
        root = ROOT / "assets/stack"
        self.assertTrue((root / "NOTICE.txt").is_file())
        names = {path.stem for path in root.glob("*.svg")}
        self.assertTrue(ON_DISK <= names)
        for name in names:
            svg = root / (name + ".svg")
            self.assertFalse(svg.is_symlink())
            self.assertLess(svg.stat().st_size, 32_768)
            image = ET.fromstring(svg.read_bytes())
            self.assertIn("viewBox", image.attrib)
            for node in image.iter():
                self.assertIn(node.tag.split("}")[-1], {
                    "svg", "title", "path", "circle", "ellipse", "g", "linearGradient",
                    "radialGradient", "stop", "text", "rect",
                })
                for key, value in node.attrib.items():
                    self.assertNotRegex(key.lower().split("}")[-1], r"^(?:on|href|src|style)")
                    self.assertIsNone(re.search(r"url\s*\((?!#)|https?:|data:", value, re.I))


if __name__ == "__main__":
    unittest.main()
