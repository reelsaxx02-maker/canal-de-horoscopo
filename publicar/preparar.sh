#!/usr/bin/env bash
# Copia de un vídeo con su portada en los 3 primeros fotogramas (0,1 s): así las redes la cogen de portada. La voz no se mueve.
# Uso: publicar/preparar.sh <video.mp4> <portada.jpg> <salida.mp4>
set -euo pipefail
ffmpeg -v error -y -i "$1" -i "$2" -filter_complex "[0:v][1:v]overlay=enable='lt(n,3)':eof_action=repeat,format=yuv420p" -c:v libx264 -preset fast -crf 20 -maxrate 8M -bufsize 16M -c:a copy -movflags +faststart "$3"
stat -c '%n %s' "$3"
