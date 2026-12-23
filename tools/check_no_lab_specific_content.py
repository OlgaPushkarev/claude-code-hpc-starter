#!/usr/bin/env python3
"""Fail if a git repo contains lab-, cluster-, or person-specific content.

Flags personal names and emails, cluster storage paths, lab/group identifiers, and the
resolved values of this account's storage environment variables ($HOME, $SCRATCH, ...), so
personal paths are caught automatically without editing the pattern list. Edit
STATIC_PATTERNS below for your cluster, lab and collaborators.

Adapted from PerturbNMF's tools/check_no_lab_specific_content.py
(MIT License, Copyright (c) 2026 Alexandra Mo, Engreitz Lab); see NOTICE.

Usage (run inside the repo, or pass --repo):
    check_no_lab_specific_content.py              # scan all tracked files
    check_no_lab_specific_content.py --staged     # scan lines added in the index
    check_no_lab_specific_content.py --worktree   # scan lines added vs HEAD (staged + unstaged)
    check_no_lab_specific_content.py --push       # scan commits not yet on the upstream
    check_no_lab_specific_content.py --diff REF   # scan lines added since REF

Allowlists (same format as PerturbNMF, all optional, merged):
    ~/.claude/tools/lab_specific_allowlist.txt    global entries
    <repo>/tools/lab_specific_allowlist.txt       per-repo entries
    <repo>/.lab_specific_allowlist                per-repo entries
Each line is "path: <glob>" (exempt a file) or "text: <literal>" (ignore a string).
A private repo that may hold lab paths can opt out entirely with "path: *".

File contents and file paths are both checked; binary files are checked by path only.
Standard library only.
"""

from __future__ import annotations

import argparse
import fnmatch
import getpass
import os
import re
import subprocess
import sys
from pathlib import Path

# Case-insensitive regexes for content that must never be pushed.
STATIC_PATTERNS = [
    # Common HPC storage and home paths (adjust for your cluster)
    r"/scratch/",
    r"/home/users/",
    r"/home/groups/",
    r"\$\{?(?:SCRATCH|GROUP_SCRATCH|GROUP_HOME|WORK|PROJECT)\b",
    # Your cluster, storage system and node names, e.g.:
    # r"yourcluster",
    # r"/yourstorage/",
    # Lab and group identifiers, e.g.:
    # r"groups/yourlab",
    # r"yourlab_group",
    # Personal identifiers: your username and storage paths are added automatically at
    # runtime. Add your surname, first name and email domain here, e.g.:
    # r"yoursurname",
    # r"@youruniversity\.edu",
    # Collaborators and study names you never want pushed, e.g.:
    # r"collaborator_name",
    # r"study_codename",
]

# Storage env vars whose resolved values are personal or cluster-specific paths.
PATH_ENV_VARS = [
    "HOME",
    "SCRATCH",
    "WORK",
    "PROJECT",
    "GROUP_HOME",
    "GROUP_SCRATCH",
    # Add your cluster's storage variables here.
]
MIN_DYNAMIC_PATTERN_LEN = 5

GLOBAL_ALLOWLIST = Path(__file__).resolve().parent / "lab_specific_allowlist.txt"
REPO_ALLOWLISTS = ["tools/lab_specific_allowlist.txt", ".lab_specific_allowlist"]


def dynamic_patterns() -> list[str]:
    """Escape this account's username and storage paths into regexes."""
    values = {getpass.getuser()}
    for var in PATH_ENV_VARS:
        value = os.environ.get(var, "").rstrip("/")
        if value:
            values.add(value)
            values.add(os.path.realpath(value))
    return [
        re.escape(v)
        for v in sorted(values)
        if len(v) >= MIN_DYNAMIC_PATTERN_LEN and v not in ("/home", "/tmp")
    ]


def build_forbidden_re() -> re.Pattern[str]:
    patterns = STATIC_PATTERNS + dynamic_patterns()
    return re.compile("|".join(f"(?:{p})" for p in patterns), re.IGNORECASE)


def load_allowlist(paths: list[Path]) -> tuple[list[str], list[str]]:
    """Return (path globs exempt entirely, literal strings removed before matching)."""
    path_globs: list[str] = []
    literals: list[str] = []
    for path in paths:
        if not path.is_file():
            continue
        for raw in path.read_text().splitlines():
            if raw.lstrip().startswith("#"):
                continue
            line = raw.split(" #", 1)[0].strip()
            if not line:
                continue
            kind, _, value = line.partition(":")
            value = value.strip()
            if kind == "path" and value:
                path_globs.append(value)
            elif kind == "text" and value:
                literals.append(value)
            else:
                sys.exit(
                    f"{path}: cannot parse allowlist line: {raw!r} "
                    "(expected 'path: <glob>' or 'text: <literal>')"
                )
    return path_globs, literals


class Scanner:
    def __init__(self, repo_root: Path, path_globs: list[str], literals: list[str]):
        self.repo_root = repo_root
        self.path_globs = path_globs
        self.literals = literals
        self.forbidden_re = build_forbidden_re()

    def git(self, *args: str) -> str:
        return subprocess.run(
            ["git", *args],
            cwd=self.repo_root,
            capture_output=True,
            text=True,
            check=True,
        ).stdout

    def is_path_allowed(self, file_path: str) -> bool:
        return any(fnmatch.fnmatch(file_path, g) for g in self.path_globs)

    def find_hits(self, text: str) -> list[str]:
        for literal in self.literals:
            text = re.sub(re.escape(literal), "", text, flags=re.IGNORECASE)
        return [m.group(0) for m in self.forbidden_re.finditer(text)]

    def scan_tracked(self) -> list[str]:
        return self.scan_files(self.git("ls-files", "-z").split("\0"))

    def scan_untracked(self) -> list[str]:
        """Scan untracked, non-ignored files (about to be added by 'git add')."""
        files = self.git("ls-files", "-z", "--others", "--exclude-standard")
        return self.scan_files(files.split("\0"))

    def scan_files(self, file_paths: list[str]) -> list[str]:
        problems = []
        for file_path in file_paths:
            if not file_path or self.is_path_allowed(file_path):
                continue
            for hit in self.find_hits(file_path):
                problems.append(f"{file_path}: [path] matches '{hit}'")
            full = self.repo_root / file_path
            if not full.is_file() or is_binary(full):
                continue
            try:
                lines = full.read_text(errors="replace").splitlines()
            except OSError:
                continue
            for lineno, line in enumerate(lines, 1):
                for hit in self.find_hits(line):
                    problems.append(
                        f"{file_path}:{lineno}: matches '{hit}': {line.strip()[:160]}"
                    )
        return problems

    def scan_diff(self, diff_args: list[str]) -> list[str]:
        """Scan only added lines (and added or renamed file paths) in a diff."""
        problems = []
        diff = self.git(
            "diff", "--no-color", "--unified=0", "--no-ext-diff", *diff_args
        )
        current_file = None
        lineno = 0
        for line in diff.splitlines():
            if line.startswith("+++ "):
                target = line[4:]
                if target == "/dev/null":
                    current_file = None
                else:
                    # str.removeprefix needs Python 3.9; the default python3 is 3.8
                    current_file = target[2:] if target.startswith("b/") else target  # noqa: FURB188
                if current_file and not self.is_path_allowed(current_file):
                    for hit in self.find_hits(current_file):
                        problems.append(f"{current_file}: [path] matches '{hit}'")
                continue
            if line.startswith("@@"):
                m = re.search(r"\+(\d+)", line)
                lineno = int(m.group(1)) if m else 0
                continue
            if line.startswith("+") and current_file:
                if not self.is_path_allowed(current_file):
                    for hit in self.find_hits(line[1:]):
                        problems.append(
                            f"{current_file}:{lineno}: matches '{hit}': "
                            f"{line[1:].strip()[:160]}"
                        )
                lineno += 1
        return problems

    def push_base(self) -> str | None:
        """Return the ref the current branch would be pushed on top of, if any."""
        candidates = [
            ["rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{u}"],
            ["rev-parse", "--abbrev-ref", "origin/HEAD"],
        ]
        for args in candidates:
            try:
                ref = self.git(*args).strip()
            except subprocess.CalledProcessError:
                continue
            if ref:
                return ref
        return None


def is_binary(path: Path) -> bool:
    try:
        with path.open("rb") as fh:
            return b"\0" in fh.read(8192)
    except OSError:
        return True


def find_repo_root(start: Path) -> Path | None:
    result = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        cwd=start,
        capture_output=True,
        text=True,
        check=False,
    )
    return Path(result.stdout.strip()) if result.returncode == 0 else None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--repo", type=Path, default=Path.cwd(), help="Path inside the repo"
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--staged", action="store_true", help="Scan lines added in the index"
    )
    mode.add_argument(
        "--worktree", action="store_true", help="Scan lines added vs HEAD"
    )
    mode.add_argument(
        "--push", action="store_true", help="Scan commits not on the upstream"
    )
    mode.add_argument("--diff", metavar="REF", help="Scan lines added since REF")
    parser.add_argument(
        "--include-untracked",
        action="store_true",
        help="Also scan untracked, non-ignored files",
    )
    args = parser.parse_args()

    repo_root = find_repo_root(args.repo)
    if repo_root is None:
        print(f"Not a git repository: {args.repo}; nothing to check.")
        return 0

    allowlists = [GLOBAL_ALLOWLIST] + [repo_root / p for p in REPO_ALLOWLISTS]
    scanner = Scanner(repo_root, *load_allowlist(allowlists))

    if args.staged:
        problems = scanner.scan_diff(["--cached"])
    elif args.worktree:
        has_head = subprocess.run(
            ["git", "rev-parse", "--verify", "-q", "HEAD"],
            cwd=repo_root,
            capture_output=True,
            check=False,
        )
        problems = scanner.scan_diff(
            ["HEAD"] if has_head.returncode == 0 else ["--cached"]
        )
    elif args.push:
        base = scanner.push_base()
        problems = (
            scanner.scan_diff([f"{base}...HEAD"]) if base else scanner.scan_tracked()
        )
    elif args.diff:
        problems = scanner.scan_diff([f"{args.diff}...HEAD"])
    else:
        problems = scanner.scan_tracked()
    if args.include_untracked:
        problems += scanner.scan_untracked()

    if problems:
        print(f"Lab/project-specific content found in {repo_root}:\n")
        print("\n".join(problems))
        print(
            f"\n{len(problems)} hit(s). Replace with placeholders (/path/to/..., <partition>, "
            "<your_email>) or env vars. If a hit is legitimate (e.g. authorship metadata), add "
            "it to the repo's tools/lab_specific_allowlist.txt or .lab_specific_allowlist "
            "with a comment."
        )
        return 1
    print("OK: no lab/project-specific content found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
