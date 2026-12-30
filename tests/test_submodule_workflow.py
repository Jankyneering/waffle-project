import re
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github" / "workflows" / "update-submodules.yml"


def run_blocks(text):
    lines = text.splitlines()
    blocks = []
    index = 0
    while index < len(lines):
        if lines[index].strip() != "run: |":
            index += 1
            continue
        parent_indent = len(lines[index]) - len(lines[index].lstrip())
        index += 1
        block = []
        while index < len(lines):
            line = lines[index]
            indent = len(line) - len(line.lstrip())
            if line.strip() and indent <= parent_indent:
                break
            block.append(line[parent_indent + 2 :] if line.strip() else "")
            index += 1
        blocks.append("\n".join(block))
    return blocks


class SubmoduleWorkflowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = WORKFLOW.read_text(encoding="utf-8")

    def test_schedule_dispatch_and_concurrency(self):
        self.assertRegex(self.text, r"(?m)^  schedule:$")
        self.assertRegex(self.text, r"(?m)^  workflow_dispatch:$")
        self.assertIn('- cron: "23 4 * * *"', self.text)
        self.assertIn("group: software-submodule-update", self.text)
        self.assertIn("cancel-in-progress: false", self.text)

    def test_software_only_main_update_preserves_nested_pins(self):
        for source in (
            "submodules: false",
            "git submodule update --init Waffle_sw Waffle-WebUI",
            "for sm in Waffle_sw Waffle-WebUI; do",
            'git -C "$sm" fetch origin main',
            'git -C "$sm" checkout --detach origin/main',
            'git -C "$sm" submodule update --init --recursive',
            "git add -- Waffle_sw Waffle-WebUI",
        ):
            with self.subTest(source=source):
                self.assertIn(source, self.text)
        self.assertNotIn("--remote", self.text)

    def test_pr_creation_has_review_gate_and_duplicate_guard(self):
        for source in (
            "if: steps.update.outputs.changed == 'true'",
            "git diff --cached --quiet",
            "gh pr list --state open",
            'startswith("Automated submodule update")',
            'git push origin "HEAD:refs/heads/$branch"',
            "gh pr create --base main",
        ):
            with self.subTest(source=source):
                self.assertIn(source, self.text)
        for forbidden in ("gh pr merge", "gh pr ready", "git push origin main", "--auto"):
            with self.subTest(forbidden=forbidden):
                self.assertNotIn(forbidden, self.text)
        self.assertNotRegex(self.text, r"git push\s+origin\s+(?:main|HEAD:main)\b")

    def test_permissions_are_limited_to_contents_and_pull_requests(self):
        block = self.text.split("permissions:", 1)[1].split("concurrency:", 1)[0]
        permissions = set(re.findall(r"(?m)^  ([a-z-]+):", block))
        self.assertEqual(permissions, {"contents", "pull-requests"})
        self.assertIn("contents: write", block)
        self.assertIn("pull-requests: write", block)

    def test_documented_scope_matches_workflow(self):
        readme = " ".join((ROOT / "README.md").read_text(encoding="utf-8").split())
        development = " ".join(
            (ROOT / "docs" / "development.md").read_text(encoding="utf-8").split()
        )
        self.assertIn(".github/workflows/update-submodules.yml", readme)
        self.assertIn("never pushes `main` or auto-merges", readme)
        self.assertIn("Nested dependencies stay at the pins recorded", development)
        self.assertIn("04:23 UTC", development)
        self.assertIn("never pushes `main` or auto-merges", development)
        self.assertIn("`Waffle_hw` is not initialized or changed", development)

    def test_manual_update_command_matches_scope(self):
        development = (ROOT / "docs" / "development.md").read_text(encoding="utf-8")
        for source in (
            "git submodule update --init Waffle_sw Waffle-WebUI",
            "for sm in Waffle_sw Waffle-WebUI; do",
            'git -C "$sm" fetch origin main',
            'git -C "$sm" checkout --detach origin/main',
            'git -C "$sm" submodule update --init --recursive',
            "does not update `Waffle_hw`",
        ):
            with self.subTest(source=source):
                self.assertIn(source, development)
        self.assertNotIn("git submodule update --remote --recursive", development)

    @unittest.skipUnless(shutil.which("bash"), "Bash is required for shell syntax checks")
    def test_run_blocks_have_valid_bash_syntax(self):
        blocks = run_blocks(self.text)
        self.assertGreaterEqual(len(blocks), 2)
        for index, script in enumerate(blocks):
            with self.subTest(block=index):
                result = subprocess.run(
                    ["bash", "-n"],
                    input=script,
                    text=True,
                    capture_output=True,
                )
                self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
