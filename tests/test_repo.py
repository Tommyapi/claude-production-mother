"""Run: python -m unittest discover tests"""
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CLAUDE = (ROOT / "CLAUDE.md").read_text(encoding="utf-8")


class RepoTests(unittest.TestCase):
    def test_generated_files_in_sync(self):
        r = subprocess.run([sys.executable, str(ROOT / "scripts/sync.py"), "--check"],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_claude_md_stays_short(self):
        # always-loaded rules must stay short; every extra line dilutes the rest
        self.assertLessEqual(len(CLAUDE.splitlines()), 120)

    def test_eight_rules_each_with_a_test(self):
        rules = re.findall(r"^## (\d)\. ", CLAUDE, re.M)
        self.assertEqual(rules, [str(i) for i in range(1, 9)])
        self.assertEqual(CLAUDE.count("**The test:**"), 8)

    def test_no_secrets_or_private_paths(self):
        bad = [r"sk-[A-Za-z0-9]{20,}", r"ghp_[A-Za-z0-9]{20,}", r"[A-Za-z]:[/\x5c]Users[/\x5c]",
               r"\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b", r"[\w.+-]+@(gmail|qq|163)\.com"]
        for p in ROOT.rglob("*"):
            if p.is_file() and ".git" not in p.parts and p.suffix in {".md", ".mdc", ".json", ".py"}:
                text = p.read_text(encoding="utf-8")
                for pat in bad:
                    self.assertIsNone(re.search(pat, text), f"{p.name}: {pat}")

    def test_both_prompt_languages_present(self):
        en = (ROOT / "prompts/production-mother.md").read_text(encoding="utf-8")
        zh = (ROOT / "prompts/production-mother.zh.md").read_text(encoding="utf-8")
        for i in range(1, 10):
            self.assertIn(f"0{i} |", en)
            self.assertIn(f"0{i}｜", zh)


if __name__ == "__main__":
    unittest.main()
