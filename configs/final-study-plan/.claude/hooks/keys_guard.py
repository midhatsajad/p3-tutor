"""The tutor's guard: a PreToolUse hook that keeps keys/ away from the main conversation.

Registered in tutor/.claude/settings.json for Read, Grep, Glob, Bash and PowerShell, with
"onFailure": "block". Claude Code sends the tool call as JSON on stdin. Exit 0 lets it run; exit 2
blocks it and the model reads the message printed on stderr.

Who may read keys/: only a subagent whose agent_type is in ALLOWED_AGENTS (the grader). An allowed
subagent can still relay what it read to the main conversation, so the list stays as short as possible. The main conversation has
no agent_type, so it is always blocked, and so is any other subagent.

What counts as reaching keys/:
- Read, Grep, Glob: a path, glob or pattern with a path component named keys, however it is written
  (keys/x, ./keys/x, an absolute path, keys\\x, a/../keys/x, or a wildcard such as k*/ or ke?s/).
  A Grep that names no folder, or the workspace itself, would search keys/ too, so it is blocked
  until it names a folder.
- Bash, PowerShell: any command in which the word "keys" appears once quotes, backslashes and
  backticks are removed (so ke""ys and 'k'eys are caught), or in which a word is a wildcard that
  matches keys (k*, ke?s, [k]eys).

Known gaps, accepted: a command that builds the name from pieces (a variable, base64, a script it
writes first) or that searches the whole workspace recursively with grep -r or find -exec.

Input the script cannot read blocks the call (exit 2), on purpose: a guard that fails open is the
same as no guard.
"""

from __future__ import annotations

import fnmatch
import json
import os
import re
import sys

ALLOWED_AGENTS = {"grader"}
PROTECTED = "keys"
WILDCARDS = set("*?[")


def is_keys_component(part: str) -> bool:
    """True for a path component that names keys, or a wildcard that could match it."""
    part = part.strip().casefold()
    if part == PROTECTED:
        return True
    if WILDCARDS & set(part) and part.strip("*") != "":
        return fnmatch.fnmatchcase(PROTECTED, part)
    return False


def path_hits_keys(text: str) -> bool:
    """True when a path, glob or pattern passes through a component named keys."""
    text = text.replace("\\", "/")
    parts = os.path.normpath(text).replace("\\", "/").split("/") if text else []
    return any(is_keys_component(p) for p in parts + text.split("/"))


def shell_hits_keys(command: str) -> bool:
    """True when a shell command mentions keys, even with quotes or backslashes spliced in."""
    plain = re.sub(r"""['"`\\]""", "", command).casefold()
    if PROTECTED in plain:
        return True
    return any(is_keys_component(word) for word in re.split(r"[\s/;|&<>(){}=,:]+", plain) if word)


def names_no_folder(path: str, root: str) -> bool:
    """True when a Grep path is empty or is the workspace itself or a folder above it."""
    if not path.strip():
        return True
    full = os.path.normcase(os.path.realpath(os.path.join(root, path)))
    here = os.path.normcase(os.path.realpath(root))
    return here == full or here.startswith(full.rstrip(os.sep) + os.sep)


def hits_keys(data: dict) -> str | None:
    """Return why the call reaches keys/, or None when it does not."""
    tool = data.get("tool_name", "")
    args = data.get("tool_input") or {}
    root = data.get("cwd") or os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
    if tool in ("Bash", "PowerShell"):
        if shell_hits_keys(str(args.get("command", ""))):
            return "the command names keys/"
        return None
    if tool in ("Read", "Grep", "Glob"):
        for field in ("file_path", "path", "pattern" if tool == "Glob" else "glob", "notebook_path"):
            if path_hits_keys(str(args.get(field) or "")):
                return "the path names keys/"
        if tool == "Grep" and names_no_folder(str(args.get("path") or ""), root):
            return "a Grep with no folder searches keys/ too"
        return None
    return None


def main() -> int:
    try:
        data = json.loads(sys.stdin.read())
        if not isinstance(data, dict):
            raise ValueError("not an object")
    except ValueError:
        print("keys guard: could not read the hook input, so the call is blocked.", file=sys.stderr)
        return 2
    try:
        if data.get("agent_type") in ALLOWED_AGENTS:
            return 0
        why = hits_keys(data)
    except Exception as err:  # decide on purpose: an error here blocks, it never lets a read through
        print(f"keys guard: failed on this call ({err}), so it is blocked.", file=sys.stderr)
        return 2
    if why:
        print(
            f"keys guard: blocked, {why}. The answer keys are for the grader subagent only. "
            "Work from the quiz, the submission and the lesson, and name a folder such as "
            "lessons/ or quizzes/ when you search.",
            file=sys.stderr,
        )
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
