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

## Publicar (Buffer, en automático)
El dueño pidió que generar, subir y programar se haga solo, sin pedirle permiso. Son 5 vídeos al día: 7:00 diario, 11:00, 14:00, 18:00 y 21:00 (Nueva York).
1. Organización de Buffer "My organization" (`6b1ee98c77cc36a7485d6f58`). Canales del horóscopo: TikTok `matica_fuego` y Facebook `Solo Oros`, más el YouTube del horóscopo cuando aparezca conectado. El dueño puede cambiar el nombre de usuario. Nunca publiques en canales de sus otros proyectos (Datos X / dato.x18, Street Duni, Street Flavor, moorbians, selah, vaya lio), ni aquí ni en Metricool.
2. `list_posts` de cada canal (scheduled, sending, sent y error de los últimos 3 días). Buffer es la verdad: lo que ya está a una hora no se repite.
3. `python3 publicar/calendario.py 2` da lo que toca, con hora, título, texto y enlace. Para cada canal, programa por orden lo que falte. El plan gratis admite 10 en espera por canal: si se llena, lo demás queda para mañana.
   - Sube cada archivo una sola vez con `upload_asset` (url) y usa su id en todos los canales. El vídeo tiene que estar ya en `main` (`existe: true`).
   - `create_post`: `schedulingType: automatic`, `mode: customScheduled`, `dueAt` = `hora`.
   - TikTok: `tiktok.isAiGenerated: true`. Facebook: `facebook.type: reel`. YouTube: `type: short`, `title` = titulo, `categoryId: "24"`, `privacy: public`, `madeForKids: false`, `isAiGenerated: true`.
4. Si una publicación salió con error, mira el motivo y vuelve a programarla una vez en un hueco libre. Si YouTube rechaza los Shorts por la limitación del plan gratis, sigue con las otras redes y díselo al dueño una vez, sin insistir cada día.

## Reserva
El calendario dice cuántos días de reserva quedan (`dias_de_reserva`). Las parejas y los signos de 2027 se acaban el 21 de enero de 2027. Con menos de 15 días, haz también 4 vídeos nuevos cada día, después de programar:
- De 25 a 35 segundos, con el formato y el estilo de siempre. Series por turno, los 12 signos cada una: lo que cada signo esconde en el amor; lo que nunca le debes decir a cada signo; el mes de cada signo (con `cielo.py`); quién le conviene a cada signo como amigo.
- Guion en `guiones/reserva/AAAA-MM-DD-n-tema.txt`; `motor/voz.py videos/reserva <guion>` y `motor/hacer.sh` (`prev`, mirar la hoja, y final). Junto al vídeo, `ficha.json` con `titulo` y `texto` (máximo 5 etiquetas). El calendario los coge solo.
