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
  echo "Falta Python 3: instalalo desde https://www.python.org/downloads/ y volvé a correr esto.  /  retomar needs Python 3."
  exit 1
fi
if ! "$PY" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)'; then
  echo "Hace falta Python 3.8 o más nuevo: instalalo desde https://www.python.org/downloads/ y volvé a correr esto.  /  retomar needs Python 3.8+."
  exit 1
fi

mkdir -p "$DEST"
HERE="$(cd "$(dirname "$0")" 2>/dev/null && pwd || echo)"
TMP="$(mktemp -d)"
if [ -n "$HERE" ] && [ -f "$HERE/skill/retomar/retomar.py" ]; then
  cp "$HERE/skill/retomar/retomar.py" "$HERE/skill/retomar/SKILL.md" "$TMP/"
else
  curl -fsSL "$REPO/skill/retomar/retomar.py" -o "$TMP/retomar.py"
  curl -fsSL "$REPO/skill/retomar/SKILL.md" -o "$TMP/SKILL.md"
fi
"$PY" -m py_compile "$TMP/retomar.py"            # never install a file that does not run
mv "$TMP/retomar.py" "$DEST/"
# a SKILL.md you customized (without the managed line) is kept
if [ -f "$DEST/SKILL.md" ] && ! grep -q 'retomar:managed' "$DEST/SKILL.md"; then
  echo "Dejé tu SKILL.md personalizado como estaba.  /  Keeping your customized SKILL.md."
else
  mv "$TMP/SKILL.md" "$DEST/"
fi
rm -rf "$TMP"
chmod +x "$DEST/retomar.py"

echo ""
echo "retomar quedó instalado en $DEST  /  retomar is installed in $DEST"
echo "Abrí un chat NUEVO en Claude Code y escribí /retomar  /  Open a NEW Claude Code chat and type /retomar"
echo "Se actualiza solo una vez por día. Para apagarlo: export RETOMAR_NO_UPDATE=1"
