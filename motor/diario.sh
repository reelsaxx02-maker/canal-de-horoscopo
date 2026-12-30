#!/usr/bin/env bash
# Hace el vídeo diario desde guiones/diario/<fecha>.txt y lo revisa. Uso: motor/diario.sh AAAA-MM-DD [herramientas]
set -euo pipefail
R=$(cd "$(dirname "$0")/.." && pwd); H=${2:-$HOME/horoscopo-herramientas}; f=$1; D=$R/videos/diario/$f
export QWEN_BASE=$H/Base; cd "$R"
"$H/v/bin/python" motor/voz.py videos/diario "guiones/diario/$f.txt"
motor/hacer.sh "$D" prev; motor/hacer.sh "$D"
"$H/v/bin/python" motor/revisar.py "$D"
