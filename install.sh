#!/usr/bin/env sh
# Installs (or updates) the retomar skill for Claude Code, on macOS and Linux.
#
# One command, nothing else needed:
#   curl -fsSL https://raw.githubusercontent.com/soyalantapia/claude-retomar/main/install.sh | sh
#
# From a downloaded copy of the repository it uses the local files instead.
set -e

REPO="https://raw.githubusercontent.com/soyalantapia/claude-retomar/main"
DEST="${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills/retomar"

if command -v python3 >/dev/null 2>&1; then PY=python3
elif command -v python >/dev/null 2>&1; then PY=python
else
  echo "retomar needs Python 3. Install it from https://www.python.org/downloads/ and run this again."
  exit 1
fi
if ! "$PY" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)'; then
  echo "retomar needs Python 3.8 or newer. Install it from https://www.python.org/downloads/ and run this again."
  exit 1
fi

mkdir -p "$DEST"
HERE="$(cd "$(dirname "$0")" 2>/dev/null && pwd || echo)"
if [ -n "$HERE" ] && [ -f "$HERE/skill/retomar/retomar.py" ]; then
  cp "$HERE/skill/retomar/retomar.py" "$HERE/skill/retomar/SKILL.md" "$DEST/"
else
  TMP="$(mktemp -d)"
  curl -fsSL "$REPO/skill/retomar/retomar.py" -o "$TMP/retomar.py"
  curl -fsSL "$REPO/skill/retomar/SKILL.md" -o "$TMP/SKILL.md"
  "$PY" -m py_compile "$TMP/retomar.py"          # never install a file that does not run
  mv "$TMP/retomar.py" "$TMP/SKILL.md" "$DEST/"
  rm -rf "$TMP"
fi
chmod +x "$DEST/retomar.py"

echo ""
echo "retomar is installed in $DEST"
echo "Open any Claude Code chat and type:  /retomar"
echo "It updates itself from GitHub once a day. To turn that off: export RETOMAR_NO_UPDATE=1"
