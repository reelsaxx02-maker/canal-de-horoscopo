#!/usr/bin/env bash
# Uso: motor/hacer.sh <carpeta con plan.json y voz.wav> [prev]   (ver README)
set -euo pipefail
M=$(cd "$(dirname "$0")" && pwd); cd "$1"
if [ "${2:-}" = prev ]; then node "$M/render.cjs" prev; ffmpeg -v error -y -pattern_type glob -i 'pv/*.jpg' -vf scale=200:-1,tile=12x5 -frames:v 1 hoja.png; exit; fi
python3 "$M/mix.py"; node "$M/render.cjs" full
ffmpeg -v error -y -framerate 30 -i fr/%05d.jpg -i mix.wav -c:v libx264 -crf 24 -maxrate 6M -bufsize 12M -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart "$(basename "$PWD").mp4"
rm -rf fr
