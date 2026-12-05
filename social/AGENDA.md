# Agenda de redes · Hinton Method

Cuentas: TikTok **@hintonmethod** · YouTube **@HintonMethod** (Shorts). Publicación diaria a las 19:37 (Madrid) en ambas redes.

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

### 2026-12-06 · #2 half-turn
- Archivo: `social/tiktok/02-half-turn.mp4`
- Estado: APROBADO (2026-12-04)
- Texto:

```
Can you turn it half a turn in your head? Comment your answer before the reveal 👇 Train your spatial thinking 3 minutes a day: search “Hinton Method” on the App Store (free on iPhone & iPad). #puzzle #brainteaser #spatialreasoning #iqtest #geometry
```

### 2026-12-07 · #3 cube-net
- Archivo: `social/tiktok/03-cube-net.mp4`
- Estado: APROBADO (2026-12-04)
- Texto:

```
Only one of these is NOT a cube net. Which? Comment your answer before the reveal 👇 Train your spatial thinking 3 minutes a day: search “Hinton Method” on the App Store (free on iPhone & iPad). #puzzle #brainteaser #spatialreasoning #iqtest #geometry #cube #maths
```

### 2026-12-08 · #4 opposite-face
- Archivo: `social/tiktok/04-opposite-face.mp4`
- Estado: APROBADO (2026-12-04)
- Texto:

```
Fold this cube in your head: what is opposite A? Comment your answer before the reveal 👇 Train your spatial thinking 3 minutes a day: search “Hinton Method” on the App Store (free on iPhone & iPad). #puzzle #brainteaser #spatialreasoning #iqtest #geometry #cube
```

### 2026-12-09 · #5 tesseract-edges
- Archivo: `social/tiktok/05-tesseract-edges.mp4`
- Estado: APROBADO (2026-12-04)
- Texto:

```
A square has 4 edges, a cube 12. What about the 4D tesseract? Comment your answer before the reveal 👇 Train your spatial thinking 3 minutes a day: search “Hinton Method” on the App Store (free on iPhone & iPad). #puzzle #brainteaser #spatialreasoning #iqtest #geometry #tesseract #fourthdimension
```

### 2026-12-10 · #6 hidden-cubes
- Archivo: `social/tiktok/06-hidden-cubes.mp4`
- Estado: APROBADO (2026-12-04)
- Texto:

```
Most people see only 2 cubes here. Look again 👀 Comment your answer before the reveal 👇 Train your spatial thinking 3 minutes a day: search “Hinton Method” on the App Store (free on iPhone & iPad). #puzzle #brainteaser #spatialreasoning #iqtest #geometry #tesseract #fourthdimension #illusion
```

### 2026-12-11 · #7 tesseract-corners
- Archivo: `social/tiktok/07-tesseract-corners.mp4`
- Estado: APROBADO (2026-12-04)
- Texto:

```
Continue the pattern into the fourth dimension. Comment your answer before the reveal 👇 Train your spatial thinking 3 minutes a day: search “Hinton Method” on the App Store (free on iPhone & iPad). #puzzle #brainteaser #spatialreasoning #iqtest #geometry #tesseract #fourthdimension #pattern
```

## Tanda 99 (prueba del sistema, no fusionar)

### 2099-01-01 · #99 half-turn
- Archivo: `social/tiktok/99-half-turn.mp4`
- Estado: PENDIENTE DE APROBACIÓN (PR #1)
- Texto:

```
Can you turn it half a turn in your head? Comment your answer before the reveal 👇 Train your spatial thinking 3 minutes a day: search “Hinton Method” on the App Store (free on iPhone & iPad). #puzzle #brainteaser #spatialreasoning #iqtest #geometry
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
