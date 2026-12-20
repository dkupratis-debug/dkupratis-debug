"""Check both versions of the embedded README scene without a graphics runtime."""
from pathlib import Path
import re
import unittest
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
BANNERS = ("sunset-run.svg", "sunset-run-mobile.svg")
XLINK = "{http://www.w3.org/1999/xlink}href"


def art(name):
    root = ET.parse(ROOT / "assets" / name).getroot()
    return root, root.find("{*}style").text


def luminance(color):
    def linear(byte):
        channel = byte / 255
        return channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4

    r, g, b = map(linear, bytes.fromhex(color.removeprefix("#")))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


class BannerTests(unittest.TestCase):
    def test_recorded_checks_remain_visible_during_the_highlight(self):
        for name in BANNERS:
            with self.subTest(name=name):
                root, css = art(name)
                rows = {72: [], 112: []}
                for cell in root.findall(".//{*}g"):
                    point = re.fullmatch(r"translate\((\d+) (72|112)\)", cell.get("transform", ""))
                    mark = cell.find("{*}g")
                    if not point or mark is None:
                        continue
                    kind = mark.get("class", "").split(" ")[0]
                    if kind in {"checks", "hole"}:
                        self.assertEqual(mark.get("opacity"), "1")
                        rows[int(point[2])].append((int(point[1]), kind))
                self.assertEqual([c[0] for c in rows[72]], [c[0] for c in rows[112]])
                self.assertEqual([c[1] for c in rows[72]], ["checks"] * 12)
                self.assertEqual([c[1] for c in rows[112]], ["checks"] * 2 + ["hole"] * 3 + ["checks"] * 7)
                for effect in ("scan", "showGap"):
                    frames = css.split("@keyframes " + effect + " {", 1)[1].split("@", 1)[0]
                    self.assertNotRegex(frames, r"opacity\s*:")

    def test_checks_and_gaps_use_distinct_high_contrast_shapes(self):
        for name in BANNERS:
            with self.subTest(name=name):
                root, _ = art(name)
                shapes = {}
                for kind, selector in [("checks", "checks col0"), ("gap", "hole")]:
                    mark = root.find(f'.//{{*}}g[@class="{selector}"]')
                    icon = mark.find("{*}path")
                    shapes[kind] = icon.get("d")
                    self.assertTrue(shapes[kind])
                    fill = luminance(mark.find("{*}rect").get("fill"))
                    stroke = luminance(icon.get("stroke"))
                    ratio = (max(fill, stroke) + 0.05) / (min(fill, stroke) + 0.05)
                    self.assertGreaterEqual(ratio, 3, kind)
                self.assertNotEqual(shapes["checks"], shapes["gap"])

    def test_static_and_first_frame_show_the_same_result(self):
        for name in BANNERS:
            with self.subTest(name=name):
                root, css = art(name)
                for kind, initial in [("solve", "1"), ("ask", "0")]:
                    node = root.find(f'.//{{*}}g[@class="{kind}"]')
                    self.assertEqual(node.get("opacity"), initial)
                    self.assertRegex(css, rf"@keyframes {kind}\s*\{{\s*0%[^{{]*\{{\s*opacity:\s*{initial}")
                self.assertIn("3 checkout tests missing", "".join(root.itertext()))
                self.assertIn("Did they run the same tests?", "".join(root.itertext()))
                self.assertIn("Try it", "".join(root.itertext()))

    def test_river_lights_use_the_same_motion_and_train_positions(self):
        for name in BANNERS:
            with self.subTest(name=name):
                root, css = art(name)
                def positions(layer, target):
                    el = root.find(f'.//{{*}}g[@class="{layer}"]')
                    self.assertIsNotNone(el)
                    parent = next(p for p in root.iter() if el in p)
                    self.assertEqual(parent.get("transform"), "translate(421 117)")
                    return [use.get("x") for use in el if use.get(XLINK) == "#" + target]

                train = positions("train", "locomotive")
                self.assertEqual(train, ["0", "-1930.195"])
                self.assertEqual(positions("river-lights", "reflected-train"), train)
                self.assertRegex(css, r"@media \(prefers-reduced-motion: no-preference\)\s*\{\s*\.river-lights,\s*\.train\s*\{animation:across 12s linear infinite")
                ids = {"#" + node.get("id") for node in root.iter() if node.get("id")}
                for use in root.findall(".//{*}use"):
                    self.assertIn(use.get(XLINK), ids)

    def test_image_link_explains_the_result_without_motion_or_color(self):
        md = (ROOT / "README.md").read_text(encoding="utf-8")
        alt = re.search(r'<img src="assets/sunset-run\.svg"[^>]* alt="([^"]+)"', md)[1]
        for fact in ("CI Coverage Diff", "Chromium", "12", "9", "3 checkout tests", "Durango"):
            self.assertIn(fact, alt)
