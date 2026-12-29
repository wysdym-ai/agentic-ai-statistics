#!/usr/bin/env bash
# Rebuild the stats PDF from the live post.  Usage: tools/pdf/build.sh "January 2027" [out.pdf]
set -euo pipefail
MONTH="${1:?month label, e.g. \"January 2027\"}"
HERE="$(cd "$(dirname "$0")" && pwd)"
OUT="${2:-$HERE/../../wysdym-52-agentic-ai-statistics-2026.pdf}"
URL="https://www.wysdym.ai/blog/agentic-ai-statistics-2026"
CHROME="${CHROME:-$(find /opt/pw-browsers -maxdepth 3 -type f -name chrome | head -1)}"
FONTS="$HOME/.local/share/fonts/wysdym"
mkdir -p "$FONTS"
GF="https://raw.githubusercontent.com/google/fonts/main"
fc-list | grep -qi "Special Elite" || curl -fsSL -o "$FONTS/SpecialElite-Regular.ttf" "$GF/apache/specialelite/SpecialElite-Regular.ttf"
fc-list | grep -qiE ": Inter[:,]" || curl -fsSL -o "$FONTS/Inter-Variable.ttf" "$GF/ofl/inter/Inter%5Bopsz%2Cwght%5D.ttf"
fc-cache -f "$HOME/.local/share/fonts"
W="$(mktemp -d)"
cp "$HERE/origami-crane-wysdym.png" "$HERE/wysdym-wordmark-magenta.svg" "$W/"
curl -fsSL -m 60 -o "$W/post.html" "$URL"
( cd "$W" && python3 -I "$HERE/extract.py" post.html blocks.json && python3 -I "$HERE/make.py" "$MONTH" )
"$CHROME" --headless=new --no-sandbox --disable-gpu --disable-dev-shm-usage --no-pdf-header-footer \
  --virtual-time-budget=15000 --print-to-pdf="$OUT" "file://$W/stats.html" 2>/dev/null
echo "wrote $OUT"
