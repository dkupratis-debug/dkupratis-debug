"""Guard the employer-facing demo, its evidence and its still frame."""
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]


class ProfileMotion(unittest.TestCase):
    def test_cursor_tracks_the_text_and_a_still_alternative_exists(self):
        root = ET.parse(ROOT / "assets/profile-typing.svg")
        width, cursor = root.findall(".//{*}animate")
        self.assertEqual(width.get("keyTimes"), cursor.get("keyTimes"))
        mask = [int(x) for x in width.get("values").split(";")]
        ticks = [int(x) for x in cursor.get("values").split(";")]
        self.assertEqual([x + 35 for x in mask], ticks)
        still = (ROOT / "assets/profile-typing-still.svg").read_text(encoding="utf-8")
        self.assertNotRegex(still, r"<animate|animation:|@keyframes")
        self.assertIn(root.find("{*}text").text, still)
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn('media="(prefers-reduced-motion: reduce)" srcset="assets/profile-typing-still.svg"', text)

    def test_checkout_evidence(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        url = ("https://github.com/dkupratis-debug/playwright-qa-demo/blob/"
               "2bc10331dbb5084d280331838ef5af502be4007a/tests/test_checkout.py#L40-L77")
        self.assertEqual(text.count(url), 1)
        self.assertNotIn("test_checkout.py#L5-L40", text)

    def test_small_and_wide_scenes_are_complete_without_motion(self):
        for name, box in [("sunset-run", "0 0 1200 432"), ("sunset-run-mobile", "0 0 600 600")]:
            with self.subTest(scene=name):
                source = (ROOT / f"assets/{name}.svg").read_text(encoding="utf-8")
                root = ET.fromstring(source)
                self.assertEqual(root.get("viewBox"), box)
                self.assertIn("3 checkout tests missing", source)
                ids = [node.get("id") for node in root.iter() if node.get("id")]
                self.assertEqual(len(ids), len(set(ids)))
                self.assertIn("animasBalloon", ids)
                self.assertRegex(source, r'@media \(prefers-reduced-motion: no-preference\)\s*\{\s*\.valley-float ')
                self.assertIn('class="valley-blue" opacity="0"', source)
                self.assertIn('class="valley-haze" opacity="0"', source)
                self.assertIn('class="train"', source)

    def test_priority_story_links_to_its_own_example(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        section = text.split("<summary>View the ticket replay and original-priority diagram</summary>", 1)[1].split("</details>", 1)[0]
        for item in ("ticket-triage-featured-replay.gif", "priority-run.svg",
                     "test_tickets.py#L135-L173", "test_tickets.py#L177-L201"):
            self.assertIn(item, section)
        for name in ("priority-run.svg", "priority-run-mobile.svg"):
            self.assertIn(name, section)
            picture = (ROOT / "assets" / name).read_text(encoding="utf-8")
            self.assertIn("prefers-reduced-motion: no-preference", picture)
            for priority in ("Urgent", "Low", "High"):
                self.assertIn(priority, picture)
