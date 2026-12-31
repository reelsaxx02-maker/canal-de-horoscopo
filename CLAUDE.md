# Canal de horóscopo: cómo trabajar aquí

Lee antes `README.md` (series, estilo, formato de guion). Todo va en español sencillo. El repositorio es público: ni claves ni datos personales.

## Horóscopo diario
1. `git pull`. Fecha a producir: las **dos** primeras sin vídeo en `videos/diario/` empezando por mañana (hora de Nueva York). El dueño quiere dos horóscopos nuevos cada día para que se acumulen días por delante; el cielo de una fecha futura también sale de `cielo.py`.
2. `motor/instalar.sh` en segundo plano (varios minutos).
3. `~/horoscopo-herramientas/v/bin/python motor/cielo.py AAAA-MM-DD`: el cielo real de ese día.
4. Escribe `guiones/diario/AAAA-MM-DD.txt` con la misma estructura que los anteriores: gancho con el cielo del día, los 12 signos y cierre en dos golpes.
   - **Unos 10 segundos por signo** (regla del dueño, desde el 3 de enero): dos párrafos por signo, cada uno con su plano y `signo=`; el primero de amor o personas, el segundo de trabajo, dinero o uno mismo. El vídeo entero, menos de 2:50 (YouTube Shorts admite 3:00).
   - **Cada día empieza por un signo distinto:** usa el orden de `python3 publicar/calendario.py orden AAAA-MM-DD`.
   - El consejo de cada signo sale de la casa donde está la Luna y del aspecto más exacto del día. Lo que se afirme del cielo tiene que estar en la salida de `cielo.py`.
   - Órdenes pequeñas y concretas, 7 a 12 palabras por párrafo. Misterio y tensión, nunca amenazas: nada de enfermedades, muertes, rupturas seguras ni dinero prometido.
   - Lee los últimos 7 guiones y no repitas consejos, ganchos ni cierres. Cambia también los fondos del gancho, la pausa y el cierre (`luna`, `velas`, `espejo`, `reloj`, `bosque`, `mapa`, `llave`, `puerta`, `eclipse2`, `anular`…).
   - Reparte los planos del animal: además de `-cara`, usa `-perfil`, `-firme`, `-accion` o `-ojo` según el día. Excepción: `sagitario` y `virgo` en `-firme`, y `capricornio` en `-firme` o `-accion` quedan con la cabeza tapada por el nombre; con ellos usa `-cara` u otro plano que lo deje libre.
   - `aries-lejos` enseña a Saturno: úsalo solo si la frase habla de Saturno. La imagen y lo que se dice tienen que coincidir.
5. `motor/diario.sh AAAA-MM-DD` en segundo plano (15 a 30 minutos).
6. Mira `videos/diario/AAAA-MM-DD/hoja.png` y la revisión: subtítulos legibles, nada en negro, nombres que se entienden, lo que se oye igual al guion. El reconocedor escribe mal algunos signos (Pisis, Scorpio): eso no es un fallo. Si una frase sale mal, cámbiala, borra `plan.json` y repite. Si solo cambia una imagen, cambia el nombre en el guion y en `im` de `plan.json`, y vuelve a lanzar `motor/diario.sh` (la voz se conserva).
7. Sube a `main` el guion, el vídeo y `plan.json`, y envía el vídeo al dueño.

## Publicar (Buffer, en automático)
El dueño pidió que generar, subir y programar se haga solo, sin pedirle permiso. Son 7 al día: 7:00 el horóscopo del día, y otros 6 a las 9:00, 11:00, 14:00, 16:00, 18:00 y 21:00 (Nueva York). **Orden (regla del dueño):** primero los 12 signos, uno por vídeo (dos días); cuando ya han salido los 12, un día de parejas (6 vídeos); y vuelta a empezar. Nunca parejas antes de completar los 12, salvo que a un signo no le quede vídeo nuevo.

**Fechas (regla del dueño):** la fecha que se ve o se oye en un vídeo es exactamente la del día en que se publica. El diario sale solo en su día; si no llega a tiempo, no se sube otro día. Todo lo demás se hace sin fecha, sin mes y sin año. Los de los signos que dicen 2027 salen solo en enero de 2027.

**Portadas (regla del dueño):** nombre y símbolo del signo sobre el color de ese signo; ni animales ni personas. `python3 publicar/calendario.py portadas <filtro> | node portadas/portada.cjs` las hace; en un diario nuevo, haz también la suya.

1. Organización de Buffer "My organization" (`6b1ee98c77cc36a7485d6f58`). Canales del horóscopo: TikTok `matica_fuego` y Facebook `Solo Oros`, más el YouTube del horóscopo cuando aparezca conectado. El dueño puede cambiar el nombre de usuario. Nunca publiques en canales de sus otros proyectos (Datos X / dato.x18, Street Duni, Street Flavor, moorbians, selah, vaya lio), ni aquí ni en Metricool.
2. `list_posts` de cada canal (scheduled, sending, sent y error de los últimos 3 días). Buffer es la verdad: lo que ya está a una hora no se repite.
3. `python3 publicar/calendario.py 2` da lo que toca, con hora, título, texto y enlace. Para cada canal, programa por orden lo que falte. El plan gratis admite 10 en espera por canal: si se llena, lo demás queda para mañana.
   - Antes, `publicar/preparar.sh <archivo> <portada> <salida>` mete la portada en los 3 primeros fotogramas. Sube esa copia con `upload_asset` (file, y luego el PUT) una sola vez y usa su id en todos los canales.
   - El programa apunta en `publicar/programado.json` lo que reparte: súbelo a `main` al terminar.
   - `create_post`: `schedulingType: automatic`, `mode: customScheduled`, `dueAt` = `hora`.
   - TikTok: `tiktok.isAiGenerated: true`. Facebook: `facebook.type: reel`. YouTube: `type: short`, `title` = titulo, `categoryId: "24"`, `privacy: public`, `madeForKids: false`, `isAiGenerated: true`.
4. Si una publicación salió con error, mira el motivo y vuelve a programarla una vez en un hueco libre. Si YouTube rechaza los Shorts por la limitación del plan gratis, sigue con las otras redes y díselo al dueño una vez, sin insistir cada día.

## Más llamativos y siempre mejorando (regla del dueño)
- **Los 2 primeros segundos deciden.** Nombre del signo y, enseguida, una frase que pique: algo que esa persona hace y nunca ha dicho, una contradicción o una pregunta. Nada de presentaciones.
- **Deja algo abierto** al principio y ciérralo al final («hay una frase que te apaga»; la frase llega después). Que haya que quedarse para saberlo.
- **Detalles concretos** de la vida real (el mensaje borrado, la silla vacía, la llave en la mano), no ideas generales. Que diga «ese soy yo».
- Frases de 3 a 7 palabras: la cámara da un golpe con cada una. Mínimo dos frases por plano y un plano nuevo cada 3 o 4 segundos.
- El último golpe se queda en la cabeza y enlaza con el primero, para que se vuelva a ver.
- El texto de la publicación termina con una pregunta fácil de contestar.
- **No siempre el animal (regla del dueño):** en los signos de animal, y en Libra, saca también personas. Hay `-persona` (retrato) y `-persona2` (escena) de Aries, Tauro, Cáncer, Leo, Libra, Escorpio, Capricornio y Piscis; Géminis, Virgo, Sagitario y Acuario ya son personas. La mitad de los vídeos abre con la persona y la otra mitad con el animal; en el diario, cada signo lleva un plano de cada uno, alternando cuál va primero. La persona va con frases de su vida («te quedas quieto»); el animal, con las que hablan de él («el toro espera»). Varía hombre y mujer. Para no gastar siempre las mismas caras, añade de vez en cuando imágenes nuevas (`motor/imagenes.py`): siempre adultos, inventados y con ropa. Si el nombre tapa la frente, `motor/encoger.py` baja la cara. Las portadas siguen sin personas ni animales.
- **Una mejora en cada tanda** (guion, imagen, sonido o ritmo): compárala con lo anterior en la hoja de revisión y apúntala en `publicar/resultados.md`. Serio y misterioso siempre: más fuerza no es más ruido, ni sustos, ni promesas.

## Mirar qué funciona (regla del dueño)
Cada vez que se completan los 12 signos, es decir, cada día de parejas (3, 6, 9… de enero de 2027 y así cada tres días), antes de producir:
1. `list_posts` con `includeMetrics: true` y `status: sent` en los canales del horóscopo. Compara solo vídeos con 16 horas o más publicados, y cada red por separado: vistas, me gusta, compartidos, comentarios y **qué parte del vídeo se ve de media** (segundos vistos / duración).
2. Compara por tipo (signo, pareja, diario), serie, signo, duración, hora y gancho. Usa la mediana, no un solo vídeo que salió muy bien.
3. Apunta la tabla, lo aprendido y la decisión en `publicar/resultados.md`, arriba del todo, y súbelo.
4. Haz más de lo que gana y menos de lo que pierde: temas y ganchos de los próximos 8 vídeos, duración, horas (`HORAS`) o cuántas parejas salen. Un cambio por vuelta, para saber qué lo causó. Con diferencias pequeñas, no cambies nada. Se mantienen siempre el horóscopo diario, los 12 signos completos, las 7 al día y las reglas de fechas y portadas.
5. Cuéntaselo al dueño en 2 o 3 líneas: qué funcionó mejor y qué cambia.

## Publicador sin Claude
`.github/workflows/publicar.yml` lanza `publicar/robot.py` tres veces al día en GitHub: rellena Buffer hasta 10 en espera por canal con lo que dice el calendario, mete las portadas y deja el resultado en `publicar/ultimo.txt`. Así sigue publicando aunque no haya créditos. Necesita el secreto `BUFFER_API_KEY` en el repositorio. Cuando se acaban los vídeos nuevos, repite el que lleve más tiempo sin salir. Haz `git pull` antes de tocar `programado.json`. Para lanzarlo a mano: cambia `publicar/lanzar.txt` y súbelo.

## Reserva: 8 vídeos nuevos al día
Se publican 6 vídeos de un solo signo al día y se hacen 8, para que se acumulen: el dueño quiere que nunca falte qué publicar aunque un día no haya créditos. Además del diario, haz cada día **8** vídeos nuevos **sin fecha**, uno por signo, siguiendo el orden de los signos.
- De 25 a 35 segundos, con el formato y el estilo de siempre. Series, de 12 en 12: lo que escondes en el amor; lo que nunca te deben decir; por qué te alejas; lo que te hace fuerte; quién te conviene cerca.
- Guion en `guiones/reserva/NNN-signo-tema.txt` (NNN correlativo); `motor/reserva.sh` hace todos los que falten; mira cada `hoja.png`. En la cabecera del guion pon siempre el pie (5.º campo): si falta, sale "2027". Junto al vídeo, `ficha.json` con `signo`, `titulo` y `texto` (máximo 5 etiquetas). El calendario y las portadas los cogen solos.
