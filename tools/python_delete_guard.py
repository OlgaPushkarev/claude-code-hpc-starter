#!/usr/bin/env python3
"""PreToolUse guard: ask before python/R commands that can delete files.

Reads the hook payload (JSON) from stdin. If the Bash command runs a Python interpreter
(python, python3, or any <env>/bin/python*) or Rscript, the inline code (-c / -e / heredoc)
and every existing .py/.R script named on the command line are scanned for file-deletion
calls. On a hit, the hook returns permissionDecision "ask" so the user is prompted, even
when an allow rule would otherwise let the command run. Otherwise it stays silent and the
normal permission flow applies.

Known limitation: deletions inside imported modules (e.g. a project's src/ helpers) or code
run via `python -m module` are not seen.
Standard library only.
"""

import json
import os
import re
import shlex
import sys

INTERPRETER = re.compile(r"(^|[\s;&|/(])(python[0-9.]*|Rscript)(\s|$)")

DELETE_PATTERNS = [
    # Python
    r"\bos\.(remove|unlink|rmdir|removedirs)\s*\(",
    r"\bshutil\.rmtree\s*\(",
    r"\.(unlink|rmdir)\s*\(",
    r"\bsend2trash\b",
    # R
    r"\bunlink\s*\(",
    r"\bfile\.remove\s*\(",
    # Shell deletion launched from code (subprocess, os.system, system())
    r"""["'\[]\s*rm\b""",
    r"""(system|run|call|Popen|check_call|check_output)\s*\(\s*f?["'][^"']*\brm\s""",
]
DELETE_RE = re.compile("|".join(DELETE_PATTERNS))
SCRIPT_RE = re.compile(r"""[^\s'";&|<>()]+\.(py|R|r)\b""")
MAX_BYTES = 2_000_000


def find_scripts(command, cwd):
    """Return existing script paths mentioned in the command."""
    try:
        tokens = shlex.split(command, posix=True)
    except ValueError:  # unbalanced quotes, heredocs
        tokens = [m.group(0) for m in SCRIPT_RE.finditer(command)]
    # Honor a leading "cd <dir> &&" for relative script paths.
    m = re.match(r"\s*cd\s+([^\s;&]+)", command)
    if m:
        target = os.path.expanduser(m.group(1).strip("\"'"))
        cwd = target if os.path.isabs(target) else os.path.join(cwd, target)
    paths = []
    for tok in tokens:
        if not SCRIPT_RE.fullmatch(tok):
            continue
        path = os.path.expanduser(os.path.expandvars(tok))
        if not os.path.isabs(path):
            path = os.path.join(cwd, path)
        if os.path.isfile(path):
            paths.append(path)
    return paths


def scan(text):
    """Return the first few deletion-call matches in text."""
    hits = []
    for line_no, line in enumerate(text.splitlines(), 1):
        if DELETE_RE.search(line):
            hits.append(f"{line_no}: {line.strip()[:120]}")
        if len(hits) >= 3:
            break
    return hits


def main():
    try:
        payload = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    command = payload.get("tool_input", {}).get("command", "") or ""
    if not INTERPRETER.search(command):
        return 0
    cwd = payload.get("cwd") or os.getcwd()

    findings = []
    inline_hits = scan(command)
    if inline_hits:
        findings.append(("inline code", inline_hits))
    for path in find_scripts(command, cwd):
        try:
            with open(path, encoding="utf-8", errors="replace") as handle:
                hits = scan(handle.read(MAX_BYTES))
        except OSError:
            continue
        if hits:
            findings.append((path, hits))

    if not findings:
        return 0
    detail = "; ".join(f"{src} -> {' | '.join(h)}" for src, h in findings)
    print(
        json.dumps(
            {
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "permissionDecision": "ask",
                    "permissionDecisionReason": f"Python/R code can delete files: {detail}",
                }
            }
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
