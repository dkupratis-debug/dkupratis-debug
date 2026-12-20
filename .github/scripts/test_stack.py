"""The portfolio keeps the linked language row and the tech-stack row."""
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
LANGUAGES = ["python", "typescript", "javascript", "sql"]
SHORTCUT = (
    'href="https://github.com/dkupratis-debug/ticket-triage-service/blob/main/src/ticket_triage/main.py#L12-L36"',
    'href="https://github.com/dkupratis-debug/ticket-triage-service/blob/main/web/src/api.ts#L1-L20"',
    'href="https://github.com/dkupratis-debug/invoice-reconciliation/blob/main/reconcile.mjs#L66"',
    'href="https://github.com/dkupratis-debug/FlaskAppEnhanced/blob/main/tools/dashboard/collector.py#L270-L323"',
)


class StackIcons(HTMLParser):
    def __init__(self):
        super().__init__()
        self.items = []

    def handle_starttag(self, tag, attrs):
        fields = dict(attrs)
        if tag == "img" and "assets/stack/" in fields.get("src", ""):
            self.items.append((fields["src"], fields.get("alt"), fields.get("title")))


class StackTests(unittest.TestCase):
    def test_implementation_and_validation_links(self):
        page = (ROOT / "README.md").read_text(encoding="utf-8")
        account = "https://github.com/dkupratis-debug/"
        source = account + "ticket-triage-service/blob/5a61969cb1eb6ef631dccbd27f8a20853c79fbdf/src/ticket_triage/"
        for logo, path in (("fastapi", "routes.py#L72-L109"), ("sqlalchemy", "db.py#L27-L44")):
            self.assertIn(f'<a href="{source}{path}"><img src="assets/stack/{logo}.svg"', page)
        self.assertIn(f"[CSV validation test]({account}invoice-reconciliation/blob/"
                      "afbbb35e857acd5ae41daf9bfdb8cda5fd59909d/reconcile.test.mjs#L52-L64)", page)

    def test_language_shortcut_and_tech_stack_row(self):
        page = (ROOT / "README.md").read_text(encoding="utf-8")
        before, section = page.split("## Tech stack", 1)
        section, after = section.split("\n## ", 1)
        self.assertNotIn("assets/stack/", after)
        shortcut = StackIcons()
        shortcut.feed(before)
        shortcut.close()
        shortcut_ids = [Path(src).stem for src, _, _ in shortcut.items]
        self.assertEqual(shortcut_ids[:4], LANGUAGES)
        self.assertIn("html5", shortcut_ids)
        self.assertIn("css3", shortcut_ids)
        for href in SHORTCUT:
            self.assertIn(href, before)
        for src, alt, title in shortcut.items:
            self.assertEqual(src, "assets/stack/" + Path(src).stem + ".svg")
            self.assertTrue(alt and alt.strip())
            self.assertIn("·", title)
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
