#!/usr/bin/env bash
# PostToolUse hook: format Python files Claude writes or edits with ruff (PEP8, black style),
# then lint them. Lint findings (or a format failure, e.g. a syntax error) are printed to stderr
# with exit code 2, which feeds them back to Claude so it fixes them.
# ruff picks up the repo's pyproject.toml / ruff.toml settings if present; without one it uses
# ruff's default rule set (pyflakes + core pycodestyle errors). E402 (import not at top) is
# ignored because #%% cell scripts often import inside later cells.
# Set RUFF to your ruff binary (e.g. a conda env) or leave unset to use ruff on PATH.
RUFF="${RUFF:-}"
[ -x "$RUFF" ] || RUFF="$(command -v ruff || command -v black)"
[ -n "$RUFF" ] || exit 0 # no formatter available: never block edits

f="$(jq -r '.tool_input.file_path // .tool_response.filePath // empty')"
case "$f" in
  *.py | *.pyi) ;;
  *) exit 0 ;;
esac
[ -f "$f" ] || exit 0

case "$RUFF" in
  *black)
    "$RUFF" -q "$f"
    exit 0
    ;;
esac

if ! out="$("$RUFF" format "$f" 2>&1)"; then
  printf 'ruff format failed on %s:\n%s\n' "$f" "$out" >&2
  exit 2
fi

# Import sorting is mechanical and safe: apply it instead of reporting it.
"$RUFF" check --fix --select I --quiet "$f" >/dev/null 2>&1

if ! out="$("$RUFF" check --quiet --output-format concise --extend-ignore E402 "$f" 2>&1)"; then
  printf 'ruff check found issues in %s (fix them):\n%s\n' "$f" "$out" >&2
  exit 2
fi
exit 0
