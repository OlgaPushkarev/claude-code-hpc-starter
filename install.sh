#!/usr/bin/env bash
# Install the Claude Code starter kit into ~/.claude without overwriting anything.
# Existing files are left untouched and reported, so you can merge them by hand.
set -euo pipefail

KIT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DEST="${HOME}/.claude"
mkdir -p "${DEST}/skills" "${DEST}/hooks" "${DEST}/tools"

copy_new() { # src dest
  if [ -e "$2" ]; then
    echo "  exists, skipped: $2"
  else
    cp -r "$1" "$2"
    echo "  installed: $2"
  fi
}

echo "Skills:"
for skill in "${KIT}"/skills/*/; do
  copy_new "${skill%/}" "${DEST}/skills/$(basename "${skill}")"
done

echo "Hooks and tools:"
for f in "${KIT}"/hooks/* "${KIT}"/tools/*; do
  copy_new "$f" "${DEST}/$(basename "$(dirname "$f")")/$(basename "$f")"
done
chmod +x "${DEST}"/hooks/*.sh "${DEST}"/tools/*.py 2>/dev/null || true

echo "CLAUDE.md:"
copy_new "${KIT}/CLAUDE.md.template" "${DEST}/CLAUDE.md"

echo "settings.json:"
if [ -e "${DEST}/settings.json" ]; then
  echo "  exists, skipped: merge the keys from ${KIT}/settings.snippet.json by hand"
  echo "  (hooks, permissions, autoMode); do not replace the whole file."
else
  cp "${KIT}/settings.snippet.json" "${DEST}/settings.json"
  echo "  installed: ${DEST}/settings.json (edit the /path/to/... placeholders)"
fi

cat <<'EOF'

Next steps:
  1. Edit ~/.claude/settings.json: replace the /path/to/... placeholders.
  2. Edit ~/.claude/tools/check_no_lab_specific_content.py: add your names, email and study
     names to STATIC_PATTERNS (your username and storage paths are added automatically).
  3. Make sure ruff is on PATH, or set RUFF in ~/.claude/hooks/format_python.sh.
  4. Restart Claude Code and run /skills to check the skills are listed.
EOF
