# Canal de horóscopo

Shorts verticales, serios y misteriosos: el animal real de cada signo, voz grave, negro, oro y rojo.

## Series
1. **Signos 2027** (`guiones/2027`): fortuna, amor, camino, fecha clave, número y color. Aries está en `signos/aries-2027`.
2. **Parejas** (`guiones/parejas/parejas.txt`): 78 combinaciones, cuánto pegan en el amor.
3. **Diario** (`guiones/diario/AAAA-MM-DD.txt`): los 12 signos en un vídeo, con el cielo real del día.

## Estilo
- Nada de dibujos animados ni infantil. Se le está leyendo a alguien lo que le depara.
- Español latino neutro, de tú y de ustedes. Frases cortas; silencios.
- Consejos, no amenazas: sin prometer dinero ni asustar con enfermedades, muertes o rupturas.
- Los datos del cielo se calculan (`motor/cielo.py`), nunca se inventan.
- Los porcentajes de pareja son interpretación para entretener, no un cálculo científico.

## Formato de un guion
`# TÍTULO|glifo|número|#color|pie`. Después, cada línea es un plano: `imagen opciones | subtítulo / subtítulo`.
- Línea vacía: pausa. `*palabra*`: en oro. `{2027|dos mil veintisiete}`: lo que se ve y lo que se dice.
- Imagen: nombre en `biblioteca/`; en los guiones de signo se antepone el signo solo.
- Opciones: `titulo=`, `sub=`, `signo=NOMBRE+glifo`, `pct=`, `numero`, `color`, `corte`, `trueno`, `golpe`, `latido`, `silencio`, `apaga`, `final`. Los espacios se escriben con `_`.

## Hacer un vídeo
```
python motor/voz.py videos/<serie> guiones/<serie>/<nombre>.txt   # voz y plan.json
motor/hacer.sh videos/<serie>/<nombre> prev                        # hoja de revisión
motor/hacer.sh videos/<serie>/<nombre>                             # vídeo final
```
Entorno: `motor/instalar.sh` lo prepara; el diario completo se hace con `motor/diario.sh AAAA-MM-DD`. Hacen falta Node con Playwright y ffmpeg.
Voz: Qwen3-TTS 1.7B Base (Apache 2.0), narrador propio en `motor/voz/narrador.mp3`; `QWEN_BASE` apunta a una copia local del modelo. Unos 5 minutos de cálculo por minuto de voz.
Imágenes nuevas: `python motor/imagenes.py <carpeta_modelo> <claves>` con `yangsu0423/flux.2-klein-4b-int4-ov` y `openvino-genai`; pide unos 13 GB de RAM y no puede correr a la vez que la voz.

## Publicar
`python3 publicar/calendario.py 2` dice qué toca en los próximos días, con texto y enlace. El procedimiento está en `CLAUDE.md`.
