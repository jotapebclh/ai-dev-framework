"""Local, offline checks for installation, skill discovery and candidate identity."""

import re
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class PilotTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name)
        self.install = ("bash", str(ROOT / "install.sh"), ".")
        self.run_cmd(*self.install)

    def run_cmd(self, *args, ok=True):
        result = subprocess.run(args, cwd=self.repo, capture_output=True, text=True)
        if ok:
            self.assertEqual(result.returncode, 0, result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0, result.stdout)
        return result.stdout.strip()

    def test_installed_context_and_skills(self):
        entry = (self.repo / "AI_CONTEXT.md").read_text()
        self.assertIn("## Session Protocol", entry)
        self.assertIn("### Validation Gate", entry)
        self.assertIn("@.ai/rules/TEAM.md", entry)
        team = (self.repo / ".ai/rules/TEAM.md").read_text()
        for role in ("PM", "Coder", "Reviewer", "QA", "Release Manager"):
            self.assertIn(role, team)
        skills = self.repo / ".ai/skills"
        links = re.findall(r"\]\(([^)]+\.md)\)", (skills / "INDEX.md").read_text())
        for name in ("product-manager", "functional-testing", "release-manager", "agent-handoff"):
            self.assertIn(name + ".md", links)
        for path in links:
            self.assertTrue((skills / path).is_file(), path)

    def test_reinstall_preserves_project_memory(self):
        current = self.repo / ".ai/tasks/current.md"
        current.write_text("Local task in progress")
        self.run_cmd(*self.install, ok=False)
        self.assertEqual(current.read_text(), "Local task in progress")

    def prepare_repo(self):
        self.run_cmd("git", "init", "-q", "-b", "main")
        self.run_cmd("git", "config", "user.name", "Pilot test")
        self.run_cmd("git", "config", "user.email", "test@example.invalid")
        self.run_cmd("git", "config", "commit.gpgsign", "false")
        self.run_cmd("git", "config", "core.hooksPath", "/dev/null")
        self.run_cmd("git", "add", "-f", ".")
        self.run_cmd("git", "commit", "-qm", "baseline")

    def check(self, *args, ok=True):
        return self.run_cmd("bash", ".ai/check-candidate.sh", *args, ok=ok)

    def test_candidate_drift(self):
        self.prepare_repo()
        self.run_cmd("git", "switch", "-qc", "fix/tooltip")
        self.check(ok=False)
        change = self.repo / "tooltip.txt"
        change.write_text("reviewed")
        self.run_cmd("git", "add", "tooltip.txt")
        approved = self.check()
        self.assertEqual(self.check(approved), approved)
        self.check("", ok=False)
        self.check(approved.replace("fix/tooltip", "fix/other"), ok=False)
        fields = approved.split()
        self.assertEqual(fields[1], self.run_cmd("git", "rev-parse", "HEAD"))
        self.check(" ".join([fields[0], "0" * 40, fields[2]]), ok=False)
        change.write_text("not reviewed")
        self.check(approved, ok=False)
        self.run_cmd("git", "add", "tooltip.txt")
        self.check(approved, ok=False)
        updated = self.check()
        self.assertNotEqual(approved, updated)
        (self.repo / "unexpected.txt").write_text("untracked")
        self.check(updated, ok=False)

    def test_requires_task_branch(self):
        self.prepare_repo()
        change = self.repo / "change.txt"
        change.write_text("candidate")
        self.run_cmd("git", "add", "change.txt")
        self.check(ok=False)
        self.run_cmd("git", "switch", "-q", "--detach")
        self.check(ok=False)


if __name__ == "__main__":
    unittest.main()
