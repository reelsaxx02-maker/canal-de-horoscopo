# Canal de horóscopo: cómo trabajar aquí

Lee antes `README.md` (series, estilo, formato de guion). Todo va en español sencillo. El repositorio es público: ni claves ni datos personales.

## Horóscopo diario
1. `git pull`. Fecha a producir: la primera sin vídeo en `videos/diario/` empezando por mañana (hora de Nueva York), como mucho dos días por delante. Si no falta ninguna, no hagas nada.
2. `motor/instalar.sh` en segundo plano (varios minutos).
3. `~/horoscopo-herramientas/v/bin/python motor/cielo.py AAAA-MM-DD`: el cielo real de ese día.
4. Escribe `guiones/diario/AAAA-MM-DD.txt` con la misma estructura que los anteriores: gancho con el cielo del día, los 12 signos en orden y cierre en dos golpes.
   - El consejo de cada signo sale de la casa donde está la Luna y del aspecto más exacto del día. Lo que se afirme del cielo tiene que estar en la salida de `cielo.py`.
   - Una orden pequeña y concreta por signo, 7 a 12 palabras. Misterio y tensión, nunca amenazas: nada de enfermedades, muertes, rupturas seguras ni dinero prometido.
   - Lee los últimos 7 guiones y no repitas consejos, ganchos ni cierres. Cambia también los fondos del gancho, la pausa y el cierre (`luna`, `velas`, `espejo`, `reloj`, `bosque`, `mapa`, `llave`, `puerta`, `eclipse2`, `anular`…).
   - Reparte los planos del animal: además de `-cara`, usa `-perfil`, `-firme`, `-accion` o `-ojo` según el día. Excepción: `sagitario`, `virgo` y `capricornio` en `-firme` o `-accion` quedan con la cabeza tapada por el nombre; con ellos usa `-cara` u otro plano que lo deje libre.
   - `aries-lejos` enseña a Saturno: úsalo solo si la frase habla de Saturno. La imagen y lo que se dice tienen que coincidir.
5. `motor/diario.sh AAAA-MM-DD` en segundo plano (15 a 30 minutos).
6. Mira `videos/diario/AAAA-MM-DD/hoja.png` y la revisión: subtítulos legibles, nada en negro, nombres que se entienden, lo que se oye igual al guion. El reconocedor escribe mal algunos signos (Pisis, Scorpio): eso no es un fallo. Si una frase sale mal, cámbiala, borra `plan.json` y repite. Si solo cambia una imagen, cambia el nombre en el guion y en `im` de `plan.json`, y vuelve a lanzar `motor/diario.sh` (la voz se conserva).
7. Sube a `main` el guion, el vídeo y `plan.json`, y envía el vídeo al dueño.

## Publicar
El canal aún no tiene cuenta conectada. No publiques estos vídeos en las cuentas de otros proyectos del dueño.
