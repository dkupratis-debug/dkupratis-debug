"""Keep the journal, experience and released project notes easy to check."""
import unittest
from pathlib import Path


README = (Path(__file__).resolve().parents[2] / "README.md").read_text(encoding="utf-8")
SITE = "https://dkupratis-debug.github.io/"
GITHUB = "https://github.com/dkupratis-debug/"


class TutorialTests(unittest.TestCase):
    def test_journal_links(self):
        writing = README.split("## Engineering journal", 1)[1].split("\n## ", 1)[0]
        for slug, title in (
            ("missing-tests", "How to Detect Missing Playwright Tests in CI"),
            ("uptime-gaps", "How to Measure Uptime When Checks Go Missing"),
            ("windows-log-rotation", "How to Read Rotating Log Files on Windows with Python"),
        ):
            self.assertIn(f"[{title}]({SITE}journal/{slug}/)", writing)

    def test_experience_uses_known_roles(self):
        experience = README.split("## Experience", 1)[1].split("\n## ", 1)[0]
        self.assertIn("22 years", experience)
        for role in (
            "SoundTraxx, customer support",
            "CR8Haven",
            "Open Society Foundations",
            "Medidata, cloud system engineer",
            "SAP Active Global Support",
            "Cybrary",
        ):
            self.assertIn(role, experience)

    def test_other_public_projects_and_released_action(self):
        for repo in (
            "support-qa-toolkit",
            "api-test-suite",
            "log-watcher",
            "restore-drill",
            "access-review-diff",
            "mfa-coverage-review",
            "certificate-renewal-planner",
            "domain-exposure-review",
        ):
            self.assertIn(GITHUB + repo, README)
        released = next(item for item in README.splitlines() if "log-spike-action@v1" in item)
        self.assertIn("released GitHub Action", released)
        more = README.split("## More projects", 1)[1].split("\n## ", 1)[0]
        self.assertIn(GITHUB + "log-spike-action/releases/tag/v1", more)
        self.assertIn("flags error spikes in CI logs", more)
        self.assertNotIn("is a work in progress for flagging error spikes", more)


if __name__ == "__main__":
    unittest.main()
