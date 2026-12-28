# canal-de-horoscopo

Shorts animados de horóscopo: un vídeo por signo con consejos de fortuna, amor, trabajo y energía, más número y color de la suerte. Es contenido de entretenimiento.

## Estado

| Signo | Vídeo |
|---|---|
| Aries 2027 | [piloto](signos/aries-2027/aries-2027-piloto.mp4), pendiente de aprobar |
| Los otros 11 | por hacer |

Pendiente antes de publicar Aries: comprobar los dos datos de astrología del guion (Saturno en Aries durante 2027 y Júpiter favorable hasta julio).

## Carpetas

- `motor/`: común a todos los signos. `eng.js` dibuja personajes y fondos, `render.cjs` saca los fotogramas, `tts.py` genera la voz, `timeline.py` añade las pausas y `mix.py` crea la música y los efectos.
- `signos/<signo>/`: guion, voz, tiempos por palabra, escenas (`scenes.js`) y vídeo final.

## Hacer un vídeo

Hace falta Python con numpy, ffmpeg y Node con Playwright y Chromium.

```bash
motor/hacer.sh signos/aries-2027 prev   # vista previa
motor/hacer.sh signos/aries-2027        # vídeo completo
```

La voz ya está guardada. Para generarla de nuevo, ejecuta `python3 ../../motor/tts.py` desde la carpeta del signo, con la clave en la variable `ELEVENLABS_API_KEY`. No guardes nunca la clave aquí.

Para un signo nuevo: copia la carpeta de Aries y cambia `guion.txt` y `scenes.js`. Las pausas (`gap` en `timeline.py`) y los efectos (`mix.py`) van por número de palabra y ahora están ajustados a Aries. También hay que dibujar el personaje en `eng.js`.

## Guía de estilo

- Voz desde el segundo 0 y frases muy cortas.
- Cambio de plano cada 1,5-2,5 s, alternando general, medio y primer plano.
- Cabeza blanca enorme, cuerpo de cápsula, piernas de palo y trazo negro grueso.
- Un color y un accesorio por signo. La cara cambia de color con la emoción.
- Fondos detallados, uno por sección, con letrero dentro del decorado.
- Subtítulos de 1 a 3 palabras, blancos, con la palabra clave en amarillo.
- Onomatopeyas de cómic en golpes y sorpresas.
- La última frase enlaza con la primera para que el vídeo se repita en bucle.
- Consejos prácticos y positivos: sin prometer dinero ni asustar con enfermedades o rupturas.
- Personajes y escenas propios.

La tipografía es Nunito, con licencia OFL (`motor/fuentes/LICENSE`).
