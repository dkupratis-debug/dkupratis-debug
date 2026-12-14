from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from check_profile import GRID, check_grid, check_link, check_profile, check_svg

SAMPLE = ('<svg xmlns="http://www.w3.org/2000/svg" width="12" height="12">'
          '<style>.s{fill:purple}</style><rect class="s" width="10" height="10"/></svg>')


class ProfileTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.dist = Path(folder.name)
        self.light, self.dark = (self.dist / name for name in GRID)
        for file in (self.light, self.dark):
            file.write_text(SAMPLE, encoding="utf-8")

    def test_current_profile_and_both_variants(self):
        check_profile()
        check_grid(self.dist)

    def test_incomplete_or_extra_output(self):
        extra = self.dist / "extra.txt"
        extra.touch()
        with self.assertRaises(ValueError):
            check_grid(self.dist)
        extra.unlink()
        self.light.unlink()
        with self.assertRaises(ValueError):
            check_grid(self.dist)

    def test_unexpected_markup_in_either_variant(self):
        for path in (self.light, self.dark):
            for part in ("<script/>", "<foreignObject/>", '<rect onload="x"/>',
                         '<image href="https://example.org"/>', '<a href="#test"/>'):
                with self.subTest(path=path.name, markup=part):
                    path.write_text(SAMPLE.replace("</svg>", part + "</svg>"), encoding="utf-8")
                    with self.assertRaises(ValueError):
                        check_grid(self.dist)
            path.write_text(SAMPLE, encoding="utf-8")

    def test_active_or_external_styles(self):
        for style in ("url(//example.org)", "@import 'external.css'", "url(#missing)",
                      "image-set('external')", r"u\72l(elsewhere)"):
            self.dark.write_text(SAMPLE.replace("purple", style), encoding="utf-8")
            with self.assertRaises(ValueError):
                check_grid(self.dist)

    def test_oversized_or_empty_file(self):
        for size in (0, 1_000_001):
            self.light.write_bytes(b"x" * size)
            with self.assertRaises(ValueError):
                check_svg(self.light)

    def test_unexpected_xml_declarations(self):
        self.light.write_text("<!DOCTYPE svg>" + SAMPLE, encoding="utf-8")
        with self.assertRaises(ValueError):
            check_svg(self.light)

    def test_links(self):
        for link in ("../outside", "assets/missing.txt", "http://example.org", "#missing",
                     "//example.org", "https://example.org@other.example", "data:text/plain,hi"):
            with self.assertRaises(ValueError):
                check_link(link, set())
        check_link("./assets/sunset-run.svg?raw=true", set())
        check_link("#proof", {"proof"})
