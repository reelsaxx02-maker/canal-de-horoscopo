#!/usr/bin/env bash
# Uso: motor/hacer.sh signos/<carpeta> [prev]
set -euo pipefail
M=$(cd "$(dirname "$0")" && pwd); cd "$1"
[ -f words.json ] || python3 "$M/tts.py"
python3 -c "import json;w=json.load(open('words.json'));json.dump({'w':w,'dur':w[-1][2]+1.75},open('tl.json','w'),ensure_ascii=False)"
if [ "${2:-}" = prev ]; then node "$M/render.cjs" prev; exit; fi
python3 mix.py; node "$M/render.cjs" full
ffmpeg -v error -y -framerate 30 -i fr/%05d.jpg -i mix.wav -c:v libx264 -crf 21 -maxrate 8M -bufsize 16M -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart final.mp4
