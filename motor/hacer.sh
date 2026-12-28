#!/usr/bin/env bash
# Uso: motor/hacer.sh signos/aries-2027 [prev]
# "prev" solo saca dos fotogramas por plano en la carpeta pv/.
set -euo pipefail
M="$(cd "$(dirname "$0")" && pwd)"; cd "$1"; N="$(basename "$PWD")"
python3 "$M/timeline.py"
if [ "${2:-}" = prev ]; then node "$M/render.cjs" prev; exit; fi
python3 "$M/mix.py" & P=$!
node "$M/render.cjs" full; wait $P
ffmpeg -v error -y -framerate 30 -i fr/%05d.jpg -i mix.wav -af "volume=5dB,alimiter=limit=0.84:level=false:attack=3:release=60" \
  -c:v libx264 -preset veryfast -crf 23 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
  -vf "scale=out_color_matrix=bt709:out_range=tv" -c:a aac -b:a 192k -shortest -movflags +faststart "$N.mp4"
echo "Listo: $1/$N.mp4"
