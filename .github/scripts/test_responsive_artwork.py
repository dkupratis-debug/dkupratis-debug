"""Readability, motion and evidence in the second set of responsive SVGs."""
import unittest
import re
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
README = (ROOT / "README.md").read_text(encoding="utf-8")
REF = "{http://www.w3.org/1999/xlink}href"


def svg(name):
    return ET.parse(ROOT / "assets" / (name + ".svg")).getroot()


class ResponsiveArtwork(unittest.TestCase):
    def test_every_phone_image_keeps_a_full_size_alternative(self):
        for name, count in {"status-window": 1, "checkout-diff": 0, "invoice-check": 1,
                            "animas-link": 1, "profile-typing": 1, "sunset-run": 1, "priority-run": 1}.items():
            with self.subTest(name=name):
                phone = 'media="(max-width: 620px)" srcset="assets/' + name + '-mobile.svg"'
                self.assertEqual(README.count(phone), count)
                if count == 0:
                    for suffix in ("", "-mobile"):
                        self.assertIn(f"](./assets/{name}{suffix}.svg?raw=true)", README)
                for tail in README.split(phone)[1:]:
                    self.assertIn('src="assets/' + name + '.svg"', tail.split("</picture>")[0])
                root = svg(name + "-mobile")
                ids = [node.get("id") for node in root.iter() if node.get("id")]
                self.assertEqual(len(ids), len(set(ids)))
                css = "".join(el.text or "" for el in root.findall(".//{*}style"))
                self.assertIn("prefers-reduced-motion:no-preference", "".join(css.split()))

    def test_both_grids_draw_exactly_one_reading_and_287_unknowns(self):
        # Count final positions, including occurrences inherited through SVG use.
        for name, dx, dy in [("status-window", 14, 12), ("status-window-mobile", 13, 11)]:
            root = svg(name)
            ids = {el.get("id"): el for el in root.iter() if el.get("id")}
            cells = []
            observed = []

            def visit(el, x=0, y=0):
                kind = el.tag.split("}")[-1]
                if kind == "defs":
                    return
                if kind == "use":
                    visit(ids[el.get(REF)[1:]], x + int(el.get("x", 0)), y + int(el.get("y", 0)))
                if kind == "rect" and (el.get("width"), el.get("height")) == ("10", "8"):
                    pos = x + int(el.get("x")), y + int(el.get("y"))
                    cells.append(pos)
                    if el.get("id") == "swm-check" or "signal" in el.get("class", "").split():
                        observed.append(pos)
                for child in el:
                    visit(child, x, y)

            visit(root)
            self.assertEqual(len(cells), 288)
            self.assertEqual(set(cells), {(1 + col * dx, 1 + row * dy) for col in range(24) for row in range(12)})
            self.assertEqual(observed, [(1 + 23 * dx, 1 + 11 * dy)])

    def test_invoice_amounts_and_source_destination(self):
        for name in ["invoice-check", "invoice-check-mobile"]:
            labels = ["".join(el.itertext()) for el in svg(name).findall(".//{*}text")]
            for value in ["INV-101", "89.03", "89.30", "8,903 cents", "8,930 cents", "+27 cents"]:
                self.assertIn(value, labels)
        self.assertIn("https://dkupratis-debug.github.io/invoice-reconciliation/",
                      README.split('src="assets/invoice-check.svg"')[0].rsplit('<a href=', 1)[1])

    def test_banner_destination_and_contact(self):
        self.assertIn("https://dkupratis-debug.github.io/labs/ci-coverage/",
                      README.split('src="assets/sunset-run.svg"')[0])
        self.assertIn("https://dkupratis-debug.github.io/about-david-kupratis/",
                      README.split('src="assets/animas-link.svg"')[0].rsplit('<a href=', 1)[1])

    def test_each_recorded_demo_has_a_still_of_the_same_dimensions(self):
        samples = re.findall(r'<img src="(assets/demos/[^"]+)\.gif"', README)
        self.assertEqual(len(samples), 20)
        self.assertIn("Watch twenty recorded repository demos", README)
        self.assertNotIn("Watch sixteen recorded repository demos", README)
        for name in (
            "flaskappenhanced-demo",
            "sla-breach-radar-demo",
            "http-security-auditor-demo",
            "webhook-replay-debugger-demo",
        ):
            self.assertIn("assets/demos/" + name, samples)
        self.assertNotIn("whsec_demo_fictional_primary", README)
        new_alts = [
            re.search(r'src="assets/demos/' + name + r'\.gif"[^>]* alt="([^"]+)"', README)[1]
            for name in (
                "flaskappenhanced-demo",
                "sla-breach-radar-demo",
                "http-security-auditor-demo",
                "webhook-replay-debugger-demo",
            )
        ]
        existing = [
            alt for alt in re.findall(r'<img src="assets/demos/[^"]+\.gif"[^>]* alt="([^"]+)"', README)
            if alt not in new_alts
        ]
        ceiling = max(len(alt) for alt in existing)
        for alt in new_alts:
            self.assertLessEqual(len(alt), ceiling)
            self.assertGreater(len(alt), 120)
        for name in samples:
            poster = name.replace("/demos/", "/demos/posters/") + ".png"
            block = README.split('src="' + name + '.gif"')[0].rsplit('<picture>', 1)[1]
            self.assertIn('media="(prefers-reduced-motion: reduce)" srcset="' + poster + '"', block)
            gif = (ROOT / (name + ".gif")).read_bytes()
            png = (ROOT / poster).read_bytes()
            self.assertEqual(png[:8], b"\x89PNG\r\n\x1a\n")
            for axis in [0, 1]:
                size = int.from_bytes(gif[6 + axis * 2:8 + axis * 2], "little")
                self.assertGreater(size, 0)
                self.assertEqual(size, int.from_bytes(png[16 + axis * 4:20 + axis * 4], "big"))

    def test_animated_raster_images_have_static_alternatives(self):
        paths = set()
        for block in re.findall(r"<picture>[\s\S]*?</picture>", README):
            animated = re.findall(r'(?:src|srcset)="(assets/[^"?]+(?:\.gif|motion\.webp|arrival\.webp))"', block)
            for path in animated:
                self.assertNotIn(path, paths, "an animation belongs in one picture")
                paths.add(path)
                if f'<img src="{path}"' in block:
                    self.assertIn('media="(prefers-reduced-motion: reduce)"', block)
                else:
                    self.assertIn(f'media="(prefers-reduced-motion: no-preference)" srcset="{path}"', block)
                    self.assertNotRegex(block, r'<img src="[^" ]+(?:\.gif|motion\.webp|arrival\.webp)"')
        alternates = {
            "assets/ticket-triage-featured-replay.gif": "assets/ticket-triage-featured-still.webp",
            "assets/invoice-reconciliation-replay.gif": "assets/invoice-reconciliation-still.webp",
            "assets/status-monitor-replay.gif": "assets/status-monitor.png",
        }
        self.assertFalse(paths.intersection(alternates), "alternate captures should not repeat an embedded demo")
        for animation, still in alternates.items():
            self.assertIn(f"](./{animation}?raw=true)", README)
            self.assertIn(f"](./{still}?raw=true)", README)
            self.assertTrue((ROOT / animation).is_file())
            self.assertTrue((ROOT / still).is_file())
        self.assertEqual(len(paths) + len(alternates), 28)
