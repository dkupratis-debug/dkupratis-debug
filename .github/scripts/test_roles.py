"""Three flagship summaries lead to demos and tests; other projects stay grouped."""
from pathlib import Path
import re
import unittest


README = (Path(__file__).resolve().parents[2] / "README.md").read_text(encoding="utf-8")
SITE = "https://dkupratis-debug.github.io/"
GITHUB = "https://github.com/dkupratis-debug/"
FEATURED = [
    ("Ticket Triage Service", "ticket-triage-service", SITE + "ticket-triage-service/?walkthrough=1", "corrections survive a rerun", "tests/test_tickets.py#L177-L201"),
    ("Invoice Reconciliation", "invoice-reconciliation", SITE + "invoice-reconciliation/", "Runs fully client-side", "reconcile.test.mjs#L52-L64"),
    ("Status Monitor", "status-monitor", SITE + "status-monitor/", "separates missing checks from failures", "tests/test_status.py#L225-L242"),
]


class FeaturedProjectTests(unittest.TestCase):
    def test_three_flagships_lead_with_demo_and_test_evidence(self):
        featured = README.split("## Featured projects", 1)[1].split("\n## ", 1)[0]
        self.assertLess(README.index("## Featured projects"), README.index("## More projects"))
        self.assertLess(README.index("## More projects"), README.index("## Developer stack"))
        lead = featured.split("<details>", 1)[0].strip()
        self.assertNotRegex(lead, r"(?m)^\||^### |<table")
        blocks = lead.split("\n\n")
        self.assertEqual(len(blocks), len(FEATURED))
        for block, (name, repo, demo, detail, evidence) in zip(blocks, FEATURED):
            with self.subTest(repo=repo):
                lines = block.splitlines()
                self.assertEqual(len(lines), 2)
                self.assertTrue(lines[0].startswith(f"[**{name}**]({GITHUB}{repo})"))
                self.assertIn(detail, lines[0])
                self.assertIn(f"]({demo})", lines[1])
                self.assertIn(evidence, lines[1])
                self.assertRegex(lines[1], rf"{re.escape(GITHUB + repo)}/blob/[a-f0-9]{{40}}/")

    def test_other_projects_appear_once_in_the_grouped_directory(self):
        more = README.split("## More projects", 1)[1].split("\n## ", 1)[0]
        for repo in ("playwright-qa-demo", "ci-regression-report", "junit-triage", "FlaskAppEnhanced", "support-qa-toolkit", "api-test-suite", "log-watcher", "log-spike-action", "email-header-analyzer", "sla-breach-radar", "http-security-auditor", "webhook-replay-debugger", "workshop-booking"):
            with self.subTest(repo=repo):
                self.assertEqual(more.count("](" + GITHUB + repo + ")"), 1)
        self.assertIn("actions/runs/46774249004", more)
        self.assertIn("3 missing checkout tests", more)
        self.assertIn("CSRF protection", more)
        self.assertIn("tests/test_concurrency.py#L93-L139", more)
        self.assertIn("not public booking or authentication", more)


if __name__ == "__main__":
    unittest.main()
