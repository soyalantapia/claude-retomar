#!/usr/bin/env sh
# Installs the retomar skill for Claude Code into ~/.claude/skills/retomar
set -e
SRC="$(cd "$(dirname "$0")" && pwd)/skill/retomar"
DEST="${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills/retomar"
mkdir -p "$DEST"
cp "$SRC/SKILL.md" "$SRC/retomar.py" "$DEST/"
chmod +x "$DEST/retomar.py"
echo "Installed in $DEST"
echo "Open any Claude Code chat and type: /retomar"
