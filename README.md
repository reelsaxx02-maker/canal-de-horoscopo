# Canal de horóscopo

Shorts verticales con consejos para cada signo: fortuna, amor, camino, fecha clave, número y color.

**Estado:** piloto de Aries 2027 (`signos/aries-2027/aries-2027.mp4`), pendiente de aprobación. Nada publicado.

## Estilo
- El **animal real del signo**, serio y en penumbra. Nada de dibujos animados ni infantil.
- Misterio y tensión: se le está leyendo a alguien lo que le depara. Voz grave y lenta, frases cortas, silencios.
- Negro, oro y rojo sangre. Humo, ceniza, cámara lenta. Subtítulos con serifa y una palabra en oro.
- Consejos, no amenazas: sin prometer dinero ni asustar con enfermedades o rupturas.
- Los datos del cielo se comprueban antes de escribir (posiciones calculadas con `ephem`).

## Hacer un vídeo
1. `signos/<signo>/guion.txt`; `motor/tts.py` graba la voz (`ELEVENLABS_API_KEY` en el entorno, nunca en el repo).
2. `prompts.json` y `motor/imagenes.py all 720 1280`: imágenes en local con FLUX.2 klein 4B (Apache 2.0), modelo en la carpeta `k/`: `hf download yangsu0423/flux.2-klein-4b-int4-ov --local-dir k`. Necesita `openvino-genai` y unos 13 GB de RAM; cerca de 3 minutos por imagen. Elegir las buenas y guardarlas en `img/`.
3. `escenas.js` (planos y subtítulos) y `mix.py` (sonido sintetizado), con tiempos por número de palabra.
4. `motor/hacer.sh signos/<signo> prev` para revisar y sin `prev` para el vídeo final.

Requisitos: Node con Playwright, Python con numpy y ffmpeg.

## Datos usados en Aries 2027
Saturno está en Aries del 15-02-2026 al 14-04-2028. El 2 de agosto de 2027 hay eclipse total de Sol.
