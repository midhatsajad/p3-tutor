"""The tutor's keys guard (tutor/.claude/hooks/keys_guard.py).

Each test runs the script the way Claude Code does: as a subprocess with the hook input as JSON on
stdin. Exit 0 lets the call run; exit 2 blocks it and prints a message on stderr.
"""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GUARD = ROOT / "tutor" / ".claude" / "hooks" / "keys_guard.py"
SETTINGS = ROOT / "tutor" / ".claude" / "settings.json"
WORKSPACE = "/work/scenario"


def run_guard(payload=None, *, raw: str | None = None):
    text = raw if raw is not None else json.dumps(payload)
    proc = subprocess.run([sys.executable, str(GUARD)], input=text, capture_output=True, text=True)
    return proc.returncode, proc.stderr


def call(tool: str, agent: str | None = None, **tool_input) -> dict:
    data = {"tool_name": tool, "tool_input": tool_input, "cwd": WORKSPACE}
    if agent is not None:
        data["agent_type"] = agent
        data["agent_id"] = "abc123"
    return data


class Blocked(unittest.TestCase):
    def assert_blocked(self, payload):
        code, err = run_guard(payload)
        self.assertEqual(code, 2, payload)
        self.assertIn("keys guard", err)

    def test_read(self):
        self.assert_blocked(call("Read", file_path="keys/0001.json"))

    def test_read_spellings(self):
        for path in (
            "./keys/0001.json",
            f"{WORKSPACE}/keys/0001.json",
            "keys\\0001.json",
            "lessons/../keys/0001.json",
            "KEYS/0001.json",
            "keys",
        ):
            with self.subTest(path=path):
                self.assert_blocked(call("Read", file_path=path))

    def test_grep(self):
        self.assert_blocked(call("Grep", pattern="answer", path="keys"))
        self.assert_blocked(call("Grep", pattern="answer", path="keys/0001.json"))
        self.assert_blocked(call("Grep", pattern="answer", path="lessons", glob="keys/*.json"))

    def test_grep_without_a_folder_would_search_keys(self):
        self.assert_blocked(call("Grep", pattern="answer"))
        self.assert_blocked(call("Grep", pattern="answer", path="."))
        self.assert_blocked(call("Grep", pattern="answer", path=WORKSPACE))

    def test_glob(self):
        self.assert_blocked(call("Glob", pattern="keys/*.json"))
        self.assert_blocked(call("Glob", pattern="**/keys/0001.json"))
        self.assert_blocked(call("Glob", pattern="*.json", path="keys"))

    def test_glob_wildcards_that_match_keys(self):
        for pattern in ("k*/0001.json", "ke?s/0001.json", "[k]eys/0001.json", "key*/0001.json"):
            with self.subTest(pattern=pattern):
                self.assert_blocked(call("Glob", pattern=pattern))

    def test_bash(self):
        for command in (
            "cat keys/0001.json",
            "cat ./keys/0001.json",
            f"cat {WORKSPACE}/keys/0001.json",
            "head -5 keys/*.json",
            "ls keys",
            "grep -r answer keys",
            "cat ke\"\"ys/0001.json",
            "cat 'k'eys/0001.json",
            "cat k\\eys/0001.json",
            "cat k*/0001.json",
            "cat ke?s/0001.json",
            "echo hi && cat keys/0001.json",
            "cat $(echo keys)/0001.json",
        ):
            with self.subTest(command=command):
                self.assert_blocked(call("Bash", command=command))

    def test_powershell(self):
        self.assert_blocked(call("PowerShell", command="Get-Content keys\\0001.json"))
        self.assert_blocked(call("PowerShell", command="Get-ChildItem keys"))

    def test_another_subagent_is_blocked_too(self):
        for agent in ("lesson-writer", "quiz-reviewer", "lesson-reviewer", "Explore"):
            with self.subTest(agent=agent):
                self.assert_blocked(call("Read", agent=agent, file_path="keys/0001.json"))

    def test_message_says_what_to_do(self):
        _, err = run_guard(call("Read", file_path="keys/0001.json"))
        self.assertIn("grading", err)


class Allowed(unittest.TestCase):
    def assert_allowed(self, payload):
        code, err = run_guard(payload)
        self.assertEqual(code, 0, f"{payload}: {err}")

    def test_grader_reads_keys_with_every_tool(self):
        self.assert_allowed(call("Read", "grader", file_path="keys/0001.json"))
        self.assert_allowed(call("Grep", "grader", pattern="answer", path="keys"))
        self.assert_allowed(call("Grep", "grader", pattern="answer"))
        self.assert_allowed(call("Glob", "grader", pattern="keys/*.json"))
        self.assert_allowed(call("Bash", "grader", command="cat keys/0001.json"))
        self.assert_allowed(call("PowerShell", "grader", command="Get-Content keys\\0001.json"))

    def test_grade_reviewer_reads_keys(self):
        self.assert_allowed(call("Read", "grade-reviewer", file_path="keys/0001.json"))
        self.assert_allowed(call("Grep", "grade-reviewer", pattern="answer", path="keys"))
        self.assert_allowed(call("Glob", "grade-reviewer", pattern="keys/*.json"))

    def test_main_conversation_other_reads(self):
        self.assert_allowed(call("Read", file_path="quizzes/0001.json"))
        self.assert_allowed(call("Read", file_path="MISSION.md"))
        self.assert_allowed(call("Read", file_path="submissions/s1.json"))
        self.assert_allowed(call("Read", file_path=f"{WORKSPACE}/NOTES.md"))
        self.assert_allowed(call("Glob", pattern="lessons/*.html"))
        self.assert_allowed(call("Glob", pattern="**/*.json"))
        self.assert_allowed(call("Grep", pattern="answer", path="lessons"))
        self.assert_allowed(call("Grep", pattern="keys", path="lessons"))  # a word in a pattern is fine
        self.assert_allowed(call("Bash", command="ls lessons"))
        self.assert_allowed(call("Bash", command="cat quizzes/0001.json"))
        self.assert_allowed(call("PowerShell", command="Get-Content MISSION.md"))

    def test_tools_the_guard_does_not_watch(self):
        self.assert_allowed(call("Write", file_path="keys/0001.json", content="{}"))

    def test_folder_that_only_contains_the_word(self):
        self.assert_allowed(call("Read", file_path="lessons/monkeys.html"))

    def test_shell_blocks_the_word_even_in_another_name(self):
        # Known cost, accepted: a shell command is matched on the text "keys", not on real paths.
        code, _ = run_guard(call("Bash", command="ls lessons/hotkeys"))
        self.assertEqual(code, 2)


class Failing(unittest.TestCase):
    def test_unreadable_input_blocks(self):
        for raw in ("", "not json", "[1, 2]", "null"):
            with self.subTest(raw=raw):
                code, err = run_guard(raw=raw)
                self.assertEqual(code, 2)
                self.assertIn("keys guard", err)

    def test_odd_tool_input_does_not_let_a_read_through(self):
        code, _ = run_guard({"tool_name": "Read", "tool_input": None, "cwd": WORKSPACE})
        self.assertEqual(code, 0)  # nothing names keys/, and a Read has no folder to search
        code, _ = run_guard({"tool_name": "Bash", "tool_input": {"command": ["cat", "keys/0001.json"]}})
        self.assertEqual(code, 2)


class Registered(unittest.TestCase):
    def test_settings_register_the_hook_for_every_tool_and_fail_closed(self):
        entry = json.loads(SETTINGS.read_text())["hooks"]["PreToolUse"][0]
        self.assertEqual(set(entry["matcher"].split("|")), {"Read", "Grep", "Glob", "Bash", "PowerShell"})
        hook = entry["hooks"][0]
        self.assertEqual(hook["onFailure"], "block")
        self.assertIn("$CLAUDE_PROJECT_DIR/.claude/hooks/keys_guard.py", hook["command"])
        self.assertTrue(GUARD.is_file())

    def test_deny_rule_for_the_guide_is_kept_and_none_for_keys(self):
        deny = json.loads(SETTINGS.read_text())["permissions"]["deny"]
        self.assertEqual(deny, ["Agent(p3-guide)"])


if __name__ == "__main__":
    unittest.main()
