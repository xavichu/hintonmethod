# Agenda de redes · Hinton Method

Cuentas: TikTok **@hintonmethod** · YouTube **@HintonMethod** (Shorts). Publicación diaria a las 19:37 (Madrid). **Desde el 9 dic, solo YouTube Shorts** (decisión de Javier): TikTok en pausa porque Chrome comparte una única sesión web de TikTok con UMBRAL.

## Reglas
- Solo se publica lo que está en estado **APROBADO**. Los textos aprobados se publican tal cual.
- Al publicar, el estado pasa a **PUBLICADO (fecha, hora)** y se añade una línea al registro.
- TikTok solo deja editar una vez la descripción de un vídeo publicado.
- Los vídeos se generan con `social/tools/puzzles.py` (cada respuesta se comprueba con código) y `social/tools/audio_daily.py`.
- Si TikTok pide iniciar sesión, captcha o código, no se publica: se avisa a Javier.
- Tandas nuevas (desde la tanda 2): llegan como pull request con la tanda en `social/tandas/tanda-NN.json`. GitHub Actions renderiza los vídeos, los añade aquí como «PENDIENTE DE APROBACIÓN (PR #N)» y comenta la vista previa en el PR. **Fusionar el PR = aprobar**: pasan a «APROBADO» solos. Ver `social/tools/tanda.py`.

## Línea de contenidos (decisión de Javier, 4 dic)
- A partir de la tanda 2: retos **más complejos**, preferentemente de **3D y 4D** (giros de cubos, vistas y secciones, desarrollos, el teseracto: celdas, caras, giros por la cuarta dimensión, su desarrollo en cruz).
- Javier (4 dic): los vídeos con **movimientos reales del teseracto** son más interesantes → en cada tanda, al menos 3 de 7 deben ser animaciones 4D reales con `social/tools/tesseract_video.py` (rotación 4D calculada y proyectada fotograma a fotograma), variando planos de giro, colores resaltados y textos.
- Ritmo (decidido por Claude con permiso de Javier, 4 dic): **un vídeo al día a las 19:37**, sin saltarse días; la constancia pesa más que el volumen. Revisar a las 2–3 semanas con las estadísticas de TikTok Studio; si los vídeos 4D destacan, más animaciones.
- Formato de los retos: pregunta con 4 opciones → «Pause and think…» → respuesta en verde → regla. Inglés. Cada respuesta se comprueba con código antes de renderizar.

## Publicado
### 2026-12-04 · Lanzamiento
- Archivo: `social/tiktok/00-launch.mp4`
- Estado: PUBLICADO (2026-12-04, 14:27)

## Tanda 1 (5–11 dic)

### 2026-12-05 · #1 turned-or-mirrored
- Archivo: `social/tiktok/01-turned-or-mirrored.mp4`
- Estado: PUBLICADO (2026-12-05, 19:39 TikTok / 19:43 YouTube; TikTok/YouTube) — YouTube: https://youtube.com/shorts/uX2FHX3_SEU
- Texto:

```
Turned or mirrored? 90% of people pick a mirror image. Comment your answer before the reveal 👇 Train your spatial thinking 3 minutes a day: search “Hinton Method” on the App Store (free on iPhone & iPad). #puzzle #brainteaser #spatialreasoning #iqtest #geometry
```

### 2026-12-12 · #2 half-turn
- Archivo: `social/tiktok/02-half-turn.mp4`
- Estado: PUBLICADO EN YOUTUBE (2026-12-12, 07:12) — https://youtube.com/shorts/bfqsBXV0yu0 · TikTok en pausa
- Texto:

```
Can you turn it half a turn in your head? Comment your answer before the reveal 👇 Train your spatial thinking 3 minutes a day: search “Hinton Method” on the App Store (free on iPhone & iPad). #puzzle #brainteaser #spatialreasoning #iqtest #geometry
```

### 2026-12-19 · #3 cube-net
- Archivo: `social/tiktok/03-cube-net.mp4`
- Estado: APROBADO (2026-12-04)
- Texto:

```
Only one of these is NOT a cube net. Which? Comment your answer before the reveal 👇 Train your spatial thinking 3 minutes a day: search “Hinton Method” on the App Store (free on iPhone & iPad). #puzzle #brainteaser #spatialreasoning #iqtest #geometry #cube #maths
```

### 2026-12-08 · #4 opposite-face
- Archivo: `social/tiktok/04-opposite-face.mp4`
- Estado: PUBLICADO (2026-12-08, 22:49 TikTok / 22:51 YouTube; TikTok/YouTube) — YouTube: https://youtube.com/shorts/1bl0V7vBabE
- Texto:

```
Fold this cube in your head: what is opposite A? Comment your answer before the reveal 👇 Train your spatial thinking 3 minutes a day: search “Hinton Method” on the App Store (free on iPhone & iPad). #puzzle #brainteaser #spatialreasoning #iqtest #geometry #cube
```

### 2026-12-09 · #5 tesseract-edges
- Archivo: `social/tiktok/05-tesseract-edges.mp4`
- Estado: PUBLICADO EN YOUTUBE (2026-12-09, 21:15, a mano) — https://youtube.com/shorts/7rnF3DOF0-I · TikTok pendiente (APROBADO)
- Texto:

```
A square has 4 edges, a cube 12. What about the 4D tesseract? Comment your answer before the reveal 👇 Train your spatial thinking 3 minutes a day: search “Hinton Method” on the App Store (free on iPhone & iPad). #puzzle #brainteaser #spatialreasoning #iqtest #geometry #tesseract #fourthdimension
```

### 2026-12-20 · #6 hidden-cubes
- Archivo: `social/tiktok/06-hidden-cubes.mp4`
- Estado: APROBADO (2026-12-04)
- Texto:

```
Most people see only 2 cubes here. Look again 👀 Comment your answer before the reveal 👇 Train your spatial thinking 3 minutes a day: search “Hinton Method” on the App Store (free on iPhone & iPad). #puzzle #brainteaser #spatialreasoning #iqtest #geometry #tesseract #fourthdimension #illusion
```

### 2026-12-21 · #7 tesseract-corners
- Archivo: `social/tiktok/07-tesseract-corners.mp4`
- Estado: APROBADO (2026-12-04)
- Texto:

```
Continue the pattern into the fourth dimension. Comment your answer before the reveal 👇 Train your spatial thinking 3 minutes a day: search “Hinton Method” on the App Store (free on iPhone & iPad). #puzzle #brainteaser #spatialreasoning #iqtest #geometry #tesseract #fourthdimension #pattern
```

## Tanda 2 (12–18 dic)

Animaciones 4D (`social/tools/tesseract_anims.py`, cada texto comprobado con asserts sobre las matrices) alternadas con retos 3D/4D (`social/tools/puzzles.py`, respuestas comprobadas con código).

### 2026-12-10 · #8 follow-the-orange-cube (animación 4D)
- Archivo: `social/tiktok/08-follow-the-orange-cube.mp4`
- Estado: PUBLICADO EN YOUTUBE (2026-12-10, a mano a petición de Javier) — https://youtube.com/shorts/tLD-YbqmvMc · TikTok pendiente (APROBADO)
- Texto:

```
Follow the orange cube 🟧 One quarter turn through the fourth dimension and it becomes the big outer cube. Did you keep track? Comment 👇 Search “Hinton Method” on the App Store (free on iPhone & iPad). #tesseract #fourthdimension #4d #geometry #mindblown
```

### 2026-12-22 · #9 cube-slice (reto)
- Archivo: `social/tiktok/09-cube-slice.mp4`
- Estado: APROBADO (2026-12-08)
- Texto:

```
Most people say triangle. Slice a cube in your head 🔪 Comment your answer before the reveal 👇 Train your spatial thinking 3 minutes a day: search “Hinton Method” on the App Store (free on iPhone & iPad). #puzzle #brainteaser #spatialreasoning #iqtest #geometry #cube #3d
```

### 2026-12-11 · #10 two-rotations (animación 4D)
- Archivo: `social/tiktok/10-two-rotations.mp4`
- Estado: PUBLICADO EN YOUTUBE (2026-12-11, 06:30, a mano a petición de Javier) — https://youtube.com/shorts/OgTQh9zPAnQ · TikTok pendiente (APROBADO)
- Texto:

```
In 4D a shape can turn in two planes at once, with no axis at all 🤯 Can you picture it? Tell us in the comments 👇 Search “Hinton Method” on the App Store (free on iPhone & iPad). #tesseract #fourthdimension #4d #geometry #mindblown
```

### 2026-12-15 · #11 tesseract-faces (reto)
- Archivo: `social/tiktok/11-tesseract-faces.mp4`
- Estado: PUBLICADO EN YOUTUBE (2026-12-15, 13:28) — https://youtube.com/shorts/YKpRrV7rKtk · TikTok en pausa
- Texto:

```
48 is the trap. How many squares does a 4D cube have? Comment your answer before the reveal 👇 Train your spatial thinking 3 minutes a day: search “Hinton Method” on the App Store (free on iPhone & iPad). #puzzle #brainteaser #spatialreasoning #iqtest #geometry #tesseract #fourthdimension
```

### 2026-12-16 · #12 flatland-shadow (animación 4D)
- Archivo: `social/tiktok/12-flatland-shadow.mp4`
- Estado: APROBADO (2026-12-08)
- Texto:

```
A cube’s shadow is a square inside a square. A tesseract’s shadow is a cube inside a cube 🧊 Same turn, one dimension up. Did it click? Comment 👇 Search “Hinton Method” on the App Store (free on iPhone & iPad). #tesseract #fourthdimension #4d #geometry #mindblown #flatland
```

### 2026-12-17 · #13 tesseract-slice (reto)
- Archivo: `social/tiktok/13-tesseract-slice.mp4`
- Estado: APROBADO (2026-12-08)
- Texto:

```
A cube sliced through the middle gives a hexagon. What does a 4D cube give? Comment your answer before the reveal 👇 Train your spatial thinking 3 minutes a day: search “Hinton Method” on the App Store (free on iPhone & iPad). #puzzle #brainteaser #spatialreasoning #iqtest #geometry #tesseract #fourthdimension #octahedron
```

### 2026-12-18 · #14 tesseract-unfolds (animación 4D)
- Archivo: `social/tiktok/14-tesseract-unfolds.mp4`
- Estado: APROBADO (2026-12-08)
- Texto:

```
8 cubes in a cross fold up into a 4D cube 🧊 Salvador Dalí painted this exact net in 1954. Could you fold it in your head? Comment 👇 Search “Hinton Method” on the App Store (free on iPhone & iPad). #tesseract #fourthdimension #4d #geometry #mindblown #dali #art
```

## Vídeos sueltos (se publican en la franja de las 19:37 de su fecha)
### 2026-12-04 · «The fourth dimension» (teseracto girando de verdad)
- Archivo: `social/tiktok/extra-tesseract-turn.mp4`
- Estado: PUBLICADO (2026-12-04, 19:50 TikTok / 20:02 YouTube; TikTok/YouTube) — YouTube: https://youtube.com/shorts/OtFW09jAVPs
- Texto:

```
This is what a 4D cube looks like when it turns. 🧊 Watch the small cube become the big one: nothing breaks, it’s the shadow of a rotation through the fourth dimension. In 1888 Charles Hinton learned to picture it, cube by cube. Learn it yourself: search “Hinton Method” on the App Store. #tesseract #fourthdimension #4d #geometry #mindblown
```

## Registro
- 2026-12-04: canal de YouTube @HintonMethod creado (descripción, enlace `ct=perfil-youtube`, icono). Javier autoriza publicar también en YouTube Shorts todo lo aprobado.
- 2026-12-04: Javier aprueba el vídeo del teseracto girando y deja el ritmo en manos de Claude: uno al día a las 19:37; el del teseracto sale hoy.
- 2026-12-04: lanzamiento publicado en TikTok. Tanda 1 preparada y enviada a Javier para aprobar.
- 2026-12-04: Javier aprueba la tanda 1 y pide retos más complejos de 3D y 4D para las siguientes.
- 2026-12-04 (tarea diaria): «The fourth dimension» publicado en TikTok (@hintonmethod, en revisión al publicar) y en YouTube Shorts (@HintonMethod, público, OtFW09jAVPs). Subidas lentas en ambas (YouTube se quedó parada unos minutos y luego terminó). Comentarios: ninguno nuevo en TikTok ni en YouTube.
- 2026-12-05 (tarea diaria): #1 «Turned or mirrored?» publicado en TikTok (@hintonmethod, «Contenido en revisión» al publicar) y en YouTube Shorts (@HintonMethod, público, uX2FHX3_SEU). Subidas sin incidencias. Comentarios: ninguno en TikTok ni en YouTube.
- 2026-12-06 (tarea semanal): tanda 2 (12–18 dic) preparada: 4 animaciones 4D reales (giro XW siguiendo una celda, doble rotación XW+YZ, analogía cubo/teseracto, la cruz de 8 cubos plegándose) y 3 retos (corte de un cubo → hexágono, 24 caras del teseracto, corte de un teseracto → octaedro). Enviada a Javier para aprobar; nada se publica hasta que la apruebe.
- 2026-12-08: Javier aprueba la tanda 2 completa (7 vídeos, 12–18 dic).
- 2026-12-08 (tarea diaria): #4 «Fold this cube in your head» publicado en TikTok (@hintonmethod, «Contenido en revisión» al publicar) y en YouTube Shorts (@HintonMethod, público, 1bl0V7vBabE). Salió tarde (22:49) por la hora de ejecución de la tarea. #2 (6 dic) y #3 (7 dic) siguen APROBADO sin publicar: esos días no hubo publicación. Comentarios: ninguno en TikTok ni en YouTube. En TikTok Studio aparece además un vídeo ajeno a Hinton Method («Cómo pasar de km/h a m/s…», 5 dic, «Solo yo»).
- 2026-12-09 (a mano, 21:15): la tarea de las 19:37 no publicó. Causa: en Chrome, TikTok tenía iniciada la cuenta @umbral.tutor (la tarea de UMBRAL y la de Hinton comparten la misma sesión web de TikTok, que solo admite una cuenta). #5 publicado en YouTube Shorts (7rnF3DOF0-I); en TikTok queda pendiente. #2 y #3 siguen sin publicar.
- 2026-12-09: Javier decide seguir con YouTube Shorts; TikTok en pausa. #2 pasa al 19 dic y #3 al 20 dic (no salieron el 6 y el 7). #5 ya está en YouTube.
- 2026-12-10 (a mano): Javier pide otro vídeo con animación. #8 «Follow the orange cube» publicado en YouTube Shorts (tLD-YbqmvMc), adelantado del 12 dic. Para no dejar huecos: #2 pasa al 12 dic y #3 al 19 dic. #6 sigue programado para hoy a las 19:37.
- 2026-12-11 (a mano, 06:30): la tarea de las 19:37 del 10 dic no publicó (#6): Chrome no estaba conectado. Javier pide un vídeo con animación 4D: #10 «Two rotations at once» publicado en YouTube Shorts (OgTQh9zPAnQ), adelantado del 14 dic; recomprimido a 3,4 MB para la subida (límite de 3,8 MB del navegador). #6 pasa al 14 dic. Ojo: en Chrome YouTube estaba en la cuenta de UMBRAL; antes de subir hay que cambiar a hintonmethod@gmail.com › Hinton Method (menú de cuenta › Cambiar de cuenta).
- 2026-12-12 (tarea diaria, 07:12): #2 «Can you turn it half a turn in your head?» publicado en YouTube Shorts (@HintonMethod, público, bfqsBXV0yu0). Salió por la mañana porque la tarea se ejecutó a esa hora. Chrome estaba en otra cuenta: se cambió a hintonmethod@gmail.com › Hinton Method con el selector de cuentas. Comentarios sin responder: 2 de @StaySUNNY123 en #4 («D(F)» y «D»), ambos aciertan. Borrador: «Spot on — it's F! In a straight line of three squares, the two ends are always opposite. 🧊»
- 2026-12-12 (tarea diaria, 19:37): nada que publicar. La única entrada de hoy (#2 half-turn) ya salió en YouTube Shorts a las 07:12. No se abrió el navegador.
- 2026-12-15 (tarea diaria, 13:28): #11 «48 is the trap» publicado en YouTube Shorts (@HintonMethod, público, YKpRrV7rKtk). La ejecución prevista para el 14 dic a las 19:37 arrancó el 15 a las 13:26, así que #6 (14 dic) sigue APROBADO sin publicar; #9 (13 dic) y #7 (11 dic) tampoco están en el canal. Hay que darles fecha nueva. Comentarios: Chrome se desconectó al terminar y volvió en otra cuenta, así que se miraron en las páginas públicas, no en Studio (no se verían los retenidos): solo constan 2, en #4, igual que el 12 dic (@StaySUNNY123; el borrador de respuesta está en esa línea). YouTube avisa de que los enlaces de la descripción no se pueden pulsar hasta completar una verificación única del canal.
- 2026-12-15: Javier da fecha nueva a los atrasados: #6 al 20 dic, #7 al 21 dic y #9 al 22 dic. También decide que la descripción de los Shorts termine en «link in our channel profile» en vez de la URL del App Store (en los Shorts los enlaces no se pueden pulsar); tarea diaria actualizada. La verificación del canal no hace falta mientras solo se publiquen Shorts.
- 2026-12-16 (tarea diaria, 10:16): #12 flatland-shadow NO publicado: la extensión de Chrome no estaba conectada (varios intentos desde las 10:04; el ordenador sí respondía). Esta ejecución era la prevista para el 15 dic a las 19:37. #12 sigue APROBADO con fecha de hoy, así que lo recogerá la ejecución de las 19:37 si Chrome está abierto. Comentarios sin revisar por el mismo motivo.
- 2026-12-16 (tarea diaria, 19:37): #12 flatland-shadow NO publicado: la extensión de Chrome seguía sin conectar (varios intentos de 19:37 a 19:51; el ordenador sí respondía). #12 sigue APROBADO; si no se publica hoy a mano, necesita fecha nueva (la tarea solo publica lo que tiene fecha del día). Comentarios sin revisar por el mismo motivo.
- 2026-12-17 (tarea diaria, arrancó a las 23:24 en vez de a las 19:37): #13 tesseract-slice NO publicado: la extensión de Chrome no estaba conectada (varios intentos de 23:24 a 23:44; el ordenador sí respondía). #13 sigue APROBADO, igual que #12 (16 dic): si no se publican a mano, los dos necesitan fecha nueva (la tarea solo publica lo que tiene fecha del día). Comentarios sin revisar por el mismo motivo.
- 2026-12-19 (tarea diaria, arrancó a las 18:01 en vez de a las 19:37 del 18 dic): #3 cube-net NO publicado: la extensión de Chrome no estaba conectada (varios intentos de 18:01 a 18:08; el ordenador sí respondía). #3 sigue APROBADO con fecha de hoy. Ya van cuatro días seguidos sin conexión (16–19 dic): #12, #13, #14 (18 dic, su ejecución no llegó a correr ese día) y #3 siguen APROBADO sin publicar y, salvo #3 si se publica hoy, necesitan fecha nueva. Comentarios sin revisar por el mismo motivo.
- 2026-12-19 (tarea diaria, 19:37): #3 cube-net NO publicado otra vez: la extensión de Chrome seguía sin conectar (intentos de 19:38 a 19:40; ningún navegador conectado; el Mac sí respondía). #3 sigue APROBADO y, si no se publica hoy a mano, necesita fecha nueva, igual que #12, #13 y #14. Cinco ejecuciones seguidas sin Chrome (16–19 dic). Comentarios sin revisar por el mismo motivo.
