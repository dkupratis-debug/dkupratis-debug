"""One developer stack keeps all sixteen linked, local technology icons."""
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
ON_DISK = set("python typescript javascript sql html5 css3 react fastapi flask "
              "postgresql sqlalchemy pytest playwright githubactions docker linux".split())
DISPLAYED = "python typescript javascript sql html5 css3 react fastapi flask postgresql sqlalchemy pytest playwright githubactions docker linux".split()
LANGUAGE_SOURCES = {
    "python": ("ticket-triage-service", "src/ticket_triage/main.py"),
    "typescript": ("ticket-triage-service", "web/src/api.ts"),
    "javascript": ("invoice-reconciliation", "reconcile.mjs"),
    "sql": ("FlaskAppEnhanced", "tools/dashboard/collector.py"),
}


class StackIcons(HTMLParser):
    def __init__(self):
        super().__init__()
        self.items = []
        self.links = {}
        self.anchor = None

    def handle_starttag(self, tag, attrs):
        fields = dict(attrs)
        if tag == "a":
            self.anchor = fields.get("href")
        if tag == "img" and "assets/stack/" in fields.get("src", ""):
            self.items.append((fields["src"], fields.get("alt"), fields.get("title")))
            self.links[Path(fields["src"]).stem] = self.anchor

    def handle_endtag(self, tag):
        if tag == "a":
            self.anchor = None


class StackTests(unittest.TestCase):
    def test_implementation_and_validation_links(self):
        page = (ROOT / "README.md").read_text(encoding="utf-8")
        account = "https://github.com/dkupratis-debug/"
        source = account + "ticket-triage-service/blob/5a61969cb1eb6ef631dccbd27f8a20853c79fbdf/src/ticket_triage/"
        for logo, path in (("fastapi", "routes.py#L72-L109"), ("sqlalchemy", "db.py#L27-L44")):
            self.assertIn(f'<a href="{source}{path}"><img src="assets/stack/{logo}.svg"', page)
        self.assertIn(f"[CSV validation test]({account}invoice-reconciliation/blob/"
                      "afbbb35e857acd5ae41daf9bfdb8cda5fd59909d/reconcile.test.mjs#L52-L64)", page)

    def test_one_linked_developer_stack_without_hero_badges(self):
        page = (ROOT / "README.md").read_text(encoding="utf-8")
        before, section = page.split("## Developer stack", 1)
        section, after = section.split("\n## ", 1)
        self.assertNotIn("## Tech stack", page)
        self.assertNotIn("assets/stack/", before + after)
        icons = StackIcons()
        icons.feed(section)
        icons.close()
        ids = [Path(src).stem for src, _, _ in icons.items]
        self.assertEqual(ids, DISPLAYED)
        self.assertEqual(len(ids), len(set(ids)))
        for src, alt, title in icons.items:
            self.assertEqual(src, "assets/stack/" + Path(src).stem + ".svg")
            self.assertTrue(alt and alt.strip())
            self.assertIn("·", title)
            self.assertTrue(icons.links[Path(src).stem])
        for icon, (repo, path) in LANGUAGE_SOURCES.items():
            self.assertRegex(icons.links[icon], rf"^https://github\.com/dkupratis-debug/{re.escape(repo)}/blob/[a-f0-9]{{40}}/{re.escape(path)}#L\d+(?:-L\d+)?$")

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
