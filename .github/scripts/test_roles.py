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
        for repo in ("playwright-qa-demo", "ci-regression-report", "junit-triage", "FlaskAppEnhanced", "support-qa-toolkit", "api-test-suite", "log-watcher", "log-spike-action", "sla-breach-radar", "webhook-replay-debugger", "workshop-booking"):
            with self.subTest(repo=repo):
                self.assertEqual(more.count("](" + GITHUB + repo + ")"), 1)
        self.assertIn("actions/runs/46774249004", more)
        self.assertIn("3 missing checkout tests", more)
        self.assertIn("CSRF protection", more)
        self.assertIn("tests/test_concurrency.py#L93-L139", more)
        self.assertIn("not public booking or authentication", more)
        self.assertNotIn("email-header-analyzer", more)
        self.assertNotIn("http-security-auditor", more)
        self.assertNotIn("domain-exposure-review", more)
        sla = next(item for item in more.split("- [**") if item.startswith("SLA Breach Radar**]"))
        self.assertIn("Tracks fictional P1–P4 ticket SLAs", sla.splitlines()[0])
        self.assertIn("idempotent webhook ingestion", sla)
        webhook = next(item for item in more.split("- [**") if item.startswith("Webhook Replay Debugger**]"))
        self.assertLess(more.index("### Concurrency and retries"), more.index("webhook-replay-debugger"))
        self.assertIn("Signs and verifies fictional webhook deliveries", webhook.splitlines()[0])
        self.assertIn("crypto.timingSafeEqual", webhook)
        self.assertIn("Fictional demo payloads", webhook)
        self.assertIn("https://dkupratis-debug.github.io/playground/", webhook.splitlines()[0])
        self.assertIn("runs in the browser; not a hosted receiver", webhook.splitlines()[0])
        self.assertNotIn("no hosted demo", README)
        self.assertTrue(sla.splitlines()[1].lstrip().startswith("- "))
        self.assertTrue(webhook.splitlines()[1].lstrip().startswith("- "))

    def test_header_and_http_review_stays_visible_beside_defensive_security(self):
        review = README.split("## Header and HTTP review", 1)[1].split("\n## ", 1)[0]
        defense = README.split("## Defensive security", 1)[1].split("\n## ", 1)[0]
        self.assertLess(README.index("## Header and HTTP review"), README.index("## Defensive security"))
        self.assertNotIn("<details>", review)
        self.assertIn("These offline Python tools use fictional data", defense)
        self.assertIn("Each example returns exit code 1", defense)
        for repo, detail in (
            ("email-header-analyzer", "SPF/DKIM/DMARC"),
            ("http-security-auditor", "HTTPS redirect chains"),
            ("domain-exposure-review", "lookalike domains"),
        ):
            with self.subTest(repo=repo):
                self.assertEqual(review.count("](" + GITHUB + repo + ")"), 1)
                self.assertEqual(README.count("](" + GITHUB + repo + ")"), 1)
                self.assertIn(detail, review)
        http = next(item for item in review.split("- [**") if item.startswith("HTTP Security Auditor**]"))
        self.assertIn("Audits HTTP security headers, cookies, HTTPS redirects, and TLS certificate posture.", http.splitlines()[0])
        self.assertTrue(http.splitlines()[1].lstrip().startswith("- "))
        self.assertIn("SARIF 2.1.0", http)
        self.assertIn("live `audit` command can make network requests", http)
        exposure = next(item for item in review.split("- [**") if item.startswith("Domain Exposure Review**]"))
        summary = exposure.splitlines()[0]
        self.assertIn("Offline, standard-library Go CLI", summary)
        self.assertIn("fictional domain snapshots", summary)
        self.assertIn("forgotten or unexpected subdomains", summary)
        self.assertIn("dangling CNAME candidates", summary)
        self.assertIn("weak email or certificate settings", summary)
        self.assertIn("evidence and confidence", summary)
        self.assertNotIn("domain-exposure-review", defense)
        gallery = README.split("## Recorded demos", 1)[1].split("\n## ", 1)[0]
        self.assertNotIn("domain-exposure-review", gallery)
        self.assertIn("Watch twenty recorded repository demos", gallery)


if __name__ == "__main__":
    unittest.main()
