"""The featured table lists the six pinned repositories with a demo or code link."""
from pathlib import Path
import re
import unittest


README = (Path(__file__).resolve().parents[2] / "README.md").read_text(encoding="utf-8")
SITE = "https://dkupratis-debug.github.io/"
GITHUB = "https://github.com/dkupratis-debug/"
FEATURED = [
    (
        "Ticket Triage Service",
        "ticket-triage-service",
        "FastAPI · PostgreSQL · React · TypeScript · Docker",
        SITE + "ticket-triage-service/?walkthrough=1",
        "corrections survive a rerun",
    ),
    (
        "Invoice Reconciliation",
        "invoice-reconciliation",
        "JavaScript · CSV",
        SITE + "invoice-reconciliation/",
        "Runs fully client-side",
    ),
    (
        "Status Monitor",
        "status-monitor",
        "FastAPI · PostgreSQL · React · TypeScript",
        SITE + "status-monitor/",
        "separates missing checks from failures",
    ),
    (
        "Playwright QA Demo",
        "playwright-qa-demo",
        "Playwright · pytest · GitHub Actions",
        GITHUB + "playwright-qa-demo",
        "https://github.com/dkupratis-debug/playwright-qa-demo/actions/runs/46774249004",
    ),
    (
        "CI Regression Report",
        "ci-regression-report",
        "Python · JSON",
        SITE + "labs/ci-coverage/",
        "3 missing checkout tests",
    ),
    (
        "FlaskAppEnhanced",
        "FlaskAppEnhanced",
        "Flask · pytest · Ruff",
        GITHUB + "FlaskAppEnhanced",
        "CSRF protection",
    ),
]


class FeaturedProjectTests(unittest.TestCase):
    def test_pinned_projects_in_profile_order(self):
        featured = README.split("## Featured projects", 1)[1].split("\n## ", 1)[0]
        self.assertLess(README.index("## Featured projects"), README.index("## Tech stack"))
        self.assertIn("| Project | What it does | Stack | Try it |", featured)
        rows = re.findall(r"^\| \[.+\|$", featured, re.M)
        self.assertEqual(len(rows), len(FEATURED))
        for row, (name, repo, stack, demo, detail) in zip(rows, FEATURED):
            with self.subTest(repo=repo):
                cells = [cell.strip() for cell in row.strip().strip("|").split("|")]
                self.assertEqual(len(cells), 4)
                self.assertIn(f"[**{name}**]({GITHUB}{repo})", cells[0])
                self.assertIn(detail, cells[1])
                self.assertEqual(cells[2], stack)
                self.assertIn(f"]({demo})", cells[3])


if __name__ == "__main__":
    unittest.main()
