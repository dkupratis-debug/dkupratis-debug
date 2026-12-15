"""Check that each role leads to both a demo and reproducible evidence."""
from pathlib import Path
import re
import unittest


PROFILE = (Path(__file__).resolve().parents[2] / 'README.md').read_text(encoding='utf-8')


class RoleLinksTests(unittest.TestCase):
    def test_role_table_before_gallery(self):
        intro = PROFILE.split('## Developer stack')[0]
        self.assertIn('[Projects by role ↓](#what-changed)', intro)
        rows = re.findall(r'^\| \*\*(.*?)\*\* \| (.*?) \| (.*?) \|$', intro, re.M)
        examples = [
            ('Software engineering', 'ticket-triage-service/?walkthrough=1', 'ticket-triage-service', 'tests/test_tickets.py'),
            ('QA automation', 'labs/ci-coverage/', 'ci-regression-report', 'examples/playwright/README.md'),
            ('Support engineering', 'status-monitor/#example', 'status-monitor', 'tests/test_status.py'),
            ('Defensive security', 'labs/recovery-review/#access', 'access-review-diff', 'tests/test_published_example.py'),
        ]
        self.assertEqual(len(rows), len(examples))
        guides = ('software-engineer', 'qa-automation', 'support-engineer', 'cybersecurity')
        self.assertEqual(len(rows), len(guides))
        for (label, demo, proof), (role, path, repo, file), slug in zip(rows, examples, guides):
            with self.subTest(role=role):
                self.assertEqual(label, f'[{role}](https://dkupratis-debug.github.io/{slug}/)')
                self.assertIn(f'(https://dkupratis-debug.github.io/{path})', demo)
                self.assertRegex(proof, rf'\(https://github\.com/dkupratis-debug/{repo}/blob/[a-f0-9]{{40}}/{re.escape(file)}(?:#L\d+-L\d+)?\)')


if __name__ == '__main__':
    unittest.main()
