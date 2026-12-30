"""The profile points to one canonical stack and retains safe local artwork."""
from pathlib import Path
import re
import unittest
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
ON_DISK = set("python typescript javascript sql html5 css3 react fastapi flask "
              "postgresql sqlalchemy pytest playwright githubactions docker linux".split())


class StackTests(unittest.TestCase):
    def test_featured_validation_link(self):
        page = (ROOT / "README.md").read_text(encoding="utf-8")
        account = "https://github.com/dkupratis-debug/"
        self.assertIn(f"[CSV validation test]({account}invoice-reconciliation/blob/"
                      "afbbb35e857acd5ae41daf9bfdb8cda5fd59909d/reconcile.test.mjs#L52-L64)", page)

    def test_one_canonical_stack_without_a_second_icon_directory(self):
        page = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertEqual(page.count("## Developer stack"), 1)
        section = page.split("## Developer stack", 1)[1].split("\n## ", 1)[0]
        self.assertEqual(section.count("https://dkupratis-debug.github.io/#skills"), 1)
        self.assertIn("assets/stack/NOTICE.txt", section)
        self.assertIn("**Project stack:** Python · TypeScript · Go · FastAPI · PostgreSQL · React", section)
        self.assertIn("**Support and IT background:**", section)
        self.assertNotIn('<img src="assets/stack/', page)
        self.assertNotIn("## Tech stack", page)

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
