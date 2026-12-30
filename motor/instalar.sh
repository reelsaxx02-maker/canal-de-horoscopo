#!/usr/bin/env bash
# Prepara una máquina nueva: entorno de Python y modelo de voz (unos 11 GB). Se puede repetir.
# Uso: motor/instalar.sh [carpeta]   (por defecto ~/horoscopo-herramientas)
set -euo pipefail
H=${1:-$HOME/horoscopo-herramientas}; mkdir -p "$H"
[ -x "$H/v/bin/python" ] || python3 -m venv "$H/v"
"$H/v/bin/pip" install -q --disable-pip-version-check qwen-tts==0.1.1 transformers==4.57.3 faster-whisper==1.2.1 torch==2.16.0 torchaudio==2.11.1 soundfile ephem
[ -f "$H/Base/speech_tokenizer/model.safetensors" ] && [ -f "$H/Base/model.safetensors" ] || "$H/v/bin/python" -c "import sys;from huggingface_hub import snapshot_download as d;d('Qwen/Qwen3-TTS-12Hz-1.7B-Base',local_dir=sys.argv[1])" "$H/Base"
"$H/v/bin/python" -c "from faster_whisper import WhisperModel as W;W('small',device='cpu',compute_type='int8')"
python3 -c 'import numpy' 2>/dev/null || python3 -m pip install -q numpy
command -v ffmpeg >/dev/null || { echo 'FALTA ffmpeg'; exit 1; }
node -e "require('playwright')" || { echo 'FALTA playwright'; exit 1; }
echo "LISTO: $H"
