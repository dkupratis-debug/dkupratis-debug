"""Keep the project test references and journal examples easy to inspect."""
import re
import unittest
from pathlib import Path

README = (Path(__file__).resolve().parents[2] / "README.md").read_text(encoding="utf-8")


class TutorialTests(unittest.TestCase):
    def test_example_links(self):
        for slug in ("missing-tests", "uptime-gaps", "windows-log-rotation"):
            self.assertIn(f"(https://dkupratis-debug.github.io/journal/{slug}/#example)", README)

    def test_evidence(self):
        header, section = README.split("## Featured projects", 1)
        self.assertIn("**Follow**", header)
        features = section.split("## Engineering journal")[0]
        for name, repo in (("Ticket Triage Service", "ticket-triage-service"),
                           ("Status Monitor", "status-monitor"),
                           ("Invoice Reconciliation", "invoice-reconciliation"),
                           ("CI Regression Report", "ci-regression-report")):
            part = features.split("### " + name, 1)[1].split("### ", 1)[0]
            self.assertRegex(part, rf"\*\*\[.+? test\]\(https://github\.com/dkupratis-debug/{re.escape(repo)}/blob/[0-9a-f]{{40}}/[^)]+#L\d+-L\d+\)\*\*")
