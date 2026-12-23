#!/usr/bin/env bash
# PreToolUse hook on Bash: block git commit / git push when the changes contain
# lab-, cluster-, or person-specific content. Exit code 2 blocks the tool call and
# feeds stderr back to Claude.
GUARD="$HOME/.claude/tools/check_no_lab_specific_content.py"

input="$(cat)"
cmd="$(jq -r '.tool_input.command // empty' <<<"$input")"
cwd="$(jq -r '.cwd // empty' <<<"$input")"
[ -n "$cwd" ] || cwd="$PWD"

# Honor a leading "cd <dir> &&" so the guard runs in the repo being committed or pushed.
if [[ "$cmd" =~ ^[[:space:]]*cd[[:space:]]+([^[:space:]\;\&]+) ]]; then
  target="${BASH_REMATCH[1]}"
  target="${target%\"}"
  target="${target#\"}"
  target="${target/#\~/$HOME}"
  [[ "$target" = /* ]] || target="$cwd/$target"
  [ -d "$target" ] && cwd="$target"
fi

if grep -qE '(^|[;&|[:space:]])git([[:space:]]+-C[[:space:]]+[^[:space:]]+)?[[:space:]]+push\b' <<<"$cmd"; then
  mode="--push"
elif grep -qE '(^|[;&|[:space:]])git([[:space:]]+-C[[:space:]]+[^[:space:]]+)?[[:space:]]+commit\b' <<<"$cmd"; then
  mode="--worktree"
else
  exit 0
fi

# Honor "git -C <dir>".
if [[ "$cmd" =~ git[[:space:]]+-C[[:space:]]+([^[:space:]]+) ]]; then
  target="${BASH_REMATCH[1]}"
  [[ "$target" = /* ]] || target="$cwd/$target"
  [ -d "$target" ] && cwd="$target"
fi

# Commits in a repo with no remote cannot leave this machine, so they are not checked.
# Pushes are always checked. Caveat: on a first push without an upstream, --push scans the
# current tracked files, not past commits. To publish a repo that started local-only, push a
# fresh scrubbed clone (new history) rather than adding a remote to the local repo.
if [ "$mode" = "--worktree" ] && [ -z "$(git -C "$cwd" remote 2>/dev/null)" ]; then
  exit 0
fi

# "git add ... && git commit" in one call: files are not staged yet when this hook runs,
# so also scan untracked files that the add may pick up.
extra=()
if [ "$mode" = "--worktree" ] && grep -qE '(^|[;&|[:space:]])git[[:space:]]+add\b' <<<"$cmd"; then
  extra=(--include-untracked)
fi

out="$(python3 "$GUARD" --repo "$cwd" "$mode" "${extra[@]}" 2>&1)"
status=$?
if [ "$status" -eq 1 ]; then
  echo "Blocked by lab-content guard ($mode):" >&2
  echo "$out" >&2
  exit 2
fi
exit 0
