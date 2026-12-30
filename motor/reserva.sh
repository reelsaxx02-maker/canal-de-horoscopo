#!/usr/bin/env bash
# Hace todos los vídeos de guiones/reserva que falten y los revisa. Uso: motor/reserva.sh [herramientas]
set -euo pipefail
R=$(cd "$(dirname "$0")/.." && pwd); H=${1:-$HOME/horoscopo-herramientas}; export QWEN_BASE=$H/Base; cd "$R"; F=()
for g in guiones/reserva/*.txt; do n=$(basename "$g" .txt); [ -f "videos/reserva/$n/$n.mp4" ] || F+=("$g"); done
[ ${#F[@]} -gt 0 ] || { echo 'no falta ninguno'; exit; }
"$H/v/bin/python" motor/voz.py videos/reserva "${F[@]}"
for g in "${F[@]}"; do D=$R/videos/reserva/$(basename "$g" .txt); motor/hacer.sh "$D" prev; motor/hacer.sh "$D"; "$H/v/bin/python" motor/revisar.py "$D" || true; done
