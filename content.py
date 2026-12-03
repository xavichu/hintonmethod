"""Textos de la web de Hinton Method: inglés (por defecto) y español de España.

Marcadores: {up} raíz del idioma · {asset} carpeta assets · {shot} sufijo de capturas (-es)
{btn:ct} o {btn:ct|Etiqueta} botón al App Store con campaña · {store:ct} solo la URL
{price} precio de Atlas 4D · {web} versión de navegador · {support} correo · {app_privacy} · {today}
"""

UI = {
    "en": {
        "nav_how": "How it works", "nav_learn": "Learn", "nav_app": "Get the app",
        "switch": "ES", "switch_long": "Español", "switch_title": "Leer en español",
        "support": "Support", "privacy": "Privacy", "press": "Press kit", "browser": "Play in your browser",
        "download": "Download on the App Store", "get": "Get it on the App Store",
        "price": "$3.99 / €3.99",
        "appbox": "<b>Train this in Hinton Method.</b> A geometry puzzle game that takes you from flat shapes to 3D to the fourth dimension, in three-minute sessions. 16 levels free, no account, works offline.",
        "footer": "© 2026 Javier Gonzalez. Hinton Method is an independent app, inspired by the work of Charles Howard Hinton (1853–1907). Apple and App Store are trademarks of Apple Inc.",
        "learn_index": {"title": "Learn spatial thinking and the fourth dimension · Hinton Method",
                        "desc": "Short, clear guides to mental rotation, spatial skills, the tesseract and Charles Hinton’s method.",
                        "h1": "Guides to spatial thinking",
                        "lede": "Short articles with an example, a rule you can remember, and a way to check it."},
    },
    "es": {
        "nav_how": "Cómo funciona", "nav_learn": "Aprende", "nav_app": "Descargar",
        "switch": "EN", "switch_long": "English", "switch_title": "Read in English",
        "support": "Soporte", "privacy": "Privacidad", "press": "Prensa", "browser": "Jugar en el navegador",
        "download": "Descargar en el App Store", "get": "Descárgala en el App Store",
        "price": "3,99 €",
        "appbox": "<b>Entrena esto en Hinton Method.</b> Un juego de puzles geométricos que te lleva del plano al 3D y a la cuarta dimensión, en sesiones de tres minutos. 16 niveles gratis, sin cuenta y sin conexión.",
        "footer": "© 2026 Javier Gonzalez. Hinton Method es una app independiente, inspirada en la obra de Charles Howard Hinton (1853–1907). Apple y App Store son marcas de Apple Inc.",
        "learn_index": {"title": "Aprende a pensar en el espacio y en la cuarta dimensión · Hinton Method",
                        "desc": "Guías breves y claras sobre rotación mental, habilidades espaciales, el teseracto y el método de Charles Hinton.",
                        "h1": "Guías de pensamiento espacial",
                        "lede": "Artículos breves con un ejemplo, una regla fácil de recordar y una forma de comprobarla."},
    },
}

# ------------------------------------------------------------------ artículos
ARTICLES = [
    {"id": "tesseract",
     "en": {"slug": "how-to-visualize-a-tesseract",
            "title": "How to visualize a tesseract (without losing your mind)",
            "desc": "A step-by-step way to picture the four-dimensional hypercube: build it from a point, count its parts, and watch one cube turn into the other.",
            "body": """
<p class="kicker">Fourth dimension · 6 min read</p>
<h1>How to visualize a tesseract (without losing your mind)</h1>
<p class="lede">You can’t see four dimensions. But you can build a reliable mental model of the tesseract, the same way you understand a cube from a flat drawing of one.</p>
<h2>Step 1: build it by dragging</h2>
<p>Take a point and drag it: you get a segment. Drag the segment at right angles: a square. Drag the square at right angles: a cube. The tesseract is what you get when you drag the cube in a fourth direction, at right angles to all three of ours.</p>
<p>Each drag doubles the corners and adds new edges: the old copy, the new copy, and one edge joining each old corner to its new twin.</p>
<table><tr><th>Shape</th><th>Corners</th><th>Edges</th><th>Squares</th><th>Cubes</th></tr>
<tr><td>Square (2D)</td><td>4</td><td>4</td><td>1</td><td>–</td></tr>
<tr><td>Cube (3D)</td><td>8</td><td>12</td><td>6</td><td>1</td></tr>
<tr><td>Tesseract (4D)</td><td>16</td><td>32</td><td>24</td><td>8</td></tr></table>
<div class="rule"><b>The key idea</b>Edges of the next shape = 2 × (edges of the old one) + (corners of the old one). For the tesseract: 2 × 12 + 8 = 32.</div>
<p><b>Check it yourself:</b> the cube gives 2 × 4 + 4 = 12 edges, which is right. The rule works at every step.</p>
<h2>Step 2: read the famous drawing</h2>
<p>The usual picture, a small cube inside a big one with the corners joined, is a shadow: a projection of the tesseract onto flat paper, just as a drawing of a cube is a projection onto paper. The inner and outer cubes are the “old copy” and the “new copy”. The eight slanted lines are the edges that go in the fourth direction.</p>
<p>Count the cubes hidden in it: the inner one, the outer one, and six squashed ones between them, one on each face. That makes eight, matching the table.</p>
<figure><img src="{asset}shot-hyper{shot}.jpg" alt="A tesseract projection in Hinton Method, with a slider to turn it in the XW plane" style="max-width:320px;border-radius:18px"><figcaption>The projection in Hinton Method. Move the slider and the inner cube grows until it becomes the outer one.</figcaption></figure>
<h2>Step 3: turn it</h2>
<p>When a tesseract rotates in a plane that includes the fourth direction, the inner cube swells and the outer one shrinks until they swap places. Nothing breaks or passes through anything: it only looks that way in the shadow. Watching that swap a few times is what makes the model “click”.</p>
<h2>Step 4: learn it cell by cell (Hinton’s trick)</h2>
<p>In 1888, Charles Howard Hinton didn’t try to <i>see</i> the whole hypercube at once. He gave each part a colour and a name, memorised how the cubic cells fit together, and practised turning them in his head. It’s slow at first and then surprisingly natural, a bit like learning a city by its streets instead of from a map.</p>
"""},
     "es": {"slug": "como-visualizar-un-teseracto",
            "title": "Cómo visualizar un teseracto (sin volverte loco)",
            "desc": "Un método paso a paso para imaginar el hipercubo de cuatro dimensiones: constrúyelo desde un punto, cuenta sus partes y mira cómo un cubo se convierte en el otro.",
            "body": """
<p class="kicker">Cuarta dimensión · 6 min de lectura</p>
<h1>Cómo visualizar un teseracto (sin volverte loco)</h1>
<p class="lede">No puedes ver cuatro dimensiones. Pero sí puedes construir un modelo mental fiable del teseracto, igual que entiendes un cubo a partir de un dibujo plano.</p>
<h2>Paso 1: constrúyelo arrastrando</h2>
<p>Toma un punto y arrástralo: obtienes un segmento. Arrastra el segmento en ángulo recto: un cuadrado. Arrastra el cuadrado en ángulo recto: un cubo. El teseracto es lo que sale al arrastrar el cubo en una cuarta dirección, perpendicular a las tres nuestras.</p>
<p>Cada arrastre duplica los vértices y añade aristas: la copia vieja, la copia nueva y una arista que une cada vértice viejo con su gemelo nuevo.</p>
<table><tr><th>Figura</th><th>Vértices</th><th>Aristas</th><th>Cuadrados</th><th>Cubos</th></tr>
<tr><td>Cuadrado (2D)</td><td>4</td><td>4</td><td>1</td><td>–</td></tr>
<tr><td>Cubo (3D)</td><td>8</td><td>12</td><td>6</td><td>1</td></tr>
<tr><td>Teseracto (4D)</td><td>16</td><td>32</td><td>24</td><td>8</td></tr></table>
<div class="rule"><b>La idea clave</b>Aristas de la figura siguiente = 2 × (aristas de la anterior) + (vértices de la anterior). Para el teseracto: 2 × 12 + 8 = 32.</div>
<p><b>Compruébalo:</b> para el cubo sale 2 × 4 + 4 = 12 aristas, que es correcto. La regla funciona en cada paso.</p>
<h2>Paso 2: lee el dibujo famoso</h2>
<p>La imagen habitual, un cubo pequeño dentro de uno grande con los vértices unidos, es una sombra: una proyección del teseracto sobre el papel, igual que el dibujo de un cubo es una proyección sobre el papel. Los cubos interior y exterior son la «copia vieja» y la «copia nueva». Las ocho líneas inclinadas son las aristas que van en la cuarta dirección.</p>
<p>Cuenta los cubos escondidos: el interior, el exterior y seis aplastados entre ambos, uno en cada cara. Son ocho, como dice la tabla.</p>
<figure><img src="{asset}shot-hyper{shot}.jpg" alt="Proyección de un teseracto en Hinton Method, con un control para girarlo en el plano XW" style="max-width:320px;border-radius:18px"><figcaption>La proyección en Hinton Method. Mueve el control y el cubo interior crece hasta convertirse en el exterior.</figcaption></figure>
<h2>Paso 3: gíralo</h2>
<p>Cuando un teseracto gira en un plano que incluye la cuarta dirección, el cubo interior se hincha y el exterior se encoge hasta que intercambian sus puestos. Nada se rompe ni atraviesa nada: solo lo parece en la sombra. Ver ese intercambio unas cuantas veces es lo que hace que el modelo «encaje».</p>
<h2>Paso 4: apréndelo celda a celda (el truco de Hinton)</h2>
<p>En 1888, Charles Howard Hinton no intentó <i>ver</i> el hipercubo entero de golpe. Dio a cada parte un color y un nombre, memorizó cómo encajaban las celdas cúbicas y practicó a girarlas mentalmente. Al principio es lento y luego sorprendentemente natural, como aprender una ciudad por sus calles en lugar de por el mapa.</p>
"""}},
    {"id": "rotation",
     "en": {"slug": "mental-rotation-exercises",
            "title": "Mental rotation exercises: is it turned or mirrored?",
            "desc": "The one mistake that trips everyone up in mental rotation puzzles, and a quick rule to spot a mirror image every time.",
            "body": """
<p class="kicker">Spatial skills · 5 min read</p>
<h1>Mental rotation exercises: is it turned or mirrored?</h1>
<p class="lede">Most people fail rotation puzzles for the same reason: they pick a shape that is the mirror image, not the original turned. Here is how to tell them apart.</p>
<h2>The typical mistake</h2>
<p>You are shown an L-shaped piece: a column of three squares with a foot sticking out to the <b>right</b>. Which answer is the same piece, turned? The trap is the option with the foot sticking out to the <b>left</b>. It looks right at a glance, but no turn on the table can produce it: you would have to lift the piece and flip it over like a pancake.</p>
<figure><img src="{asset}shot-challenge{shot}.jpg" alt="A rotation puzzle in Hinton Method: an L shape and four candidate answers" style="max-width:320px;border-radius:18px"><figcaption>The first challenge in Hinton Method: find the same shape, turned.</figcaption></figure>
<div class="rule"><b>The rule</b>A turn never changes “handedness”. Walk around the shape always the same way, for example clockwise from the long side: if the short side comes next in the original, it must come next in the answer. If it comes the other way round, it’s a mirror image.</div>
<h2>Check it</h2>
<p>Turn the right-footed L a quarter turn clockwise and the column lies flat, with the foot now pointing down from its left end. Read it with the rule: long side first, then the foot, in the same direction as before. The mirror version reads the other way round in every position, so no amount of turning will fix it.</p>
<h2>Why practise?</h2>
<p>In 1971, Shepard and Metzler showed that people solve these puzzles by turning the shape in their head: the further it has turned, the longer they take. A 2013 meta-analysis of 217 training studies by Uttal and colleagues found that spatial skills improve with practice, and that the gains tend to last and to carry over to untrained tasks.</p>
<h2>A three-minute routine</h2>
<p>Do ten items a day, aim for eight right, and only then make them harder: bigger angles, two moves in a row, or a third dimension. That is exactly how the Plane block in Hinton Method is built.</p>
"""},
     "es": {"slug": "ejercicios-de-rotacion-mental",
            "title": "Ejercicios de rotación mental: ¿girada o reflejada?",
            "desc": "El error que hace fallar a casi todo el mundo en los puzles de rotación mental, y una regla rápida para detectar siempre la imagen en espejo.",
            "body": """
<p class="kicker">Habilidades espaciales · 5 min de lectura</p>
<h1>Ejercicios de rotación mental: ¿girada o reflejada?</h1>
<p class="lede">Casi todo el mundo falla los puzles de rotación por lo mismo: elige la figura reflejada en un espejo, no la original girada. Así se distinguen.</p>
<h2>El error típico</h2>
<p>Te enseñan una pieza en forma de L: una columna de tres cuadrados con un pie que sale hacia la <b>derecha</b>. ¿Qué respuesta es la misma pieza, girada? La trampa es la opción con el pie hacia la <b>izquierda</b>. A primera vista parece correcta, pero ningún giro sobre la mesa la produce: tendrías que levantar la pieza y darle la vuelta como a una tortilla.</p>
<figure><img src="{asset}shot-challenge{shot}.jpg" alt="Puzle de rotación en Hinton Method: una figura en L y cuatro respuestas posibles" style="max-width:320px;border-radius:18px"><figcaption>El primer reto de Hinton Method: encuentra la misma figura, girada.</figcaption></figure>
<div class="rule"><b>La regla</b>Un giro nunca cambia la «mano» de la figura. Recórrela siempre en el mismo sentido, por ejemplo en el de las agujas del reloj desde el lado largo: si en el original viene después el lado corto, en la respuesta también tiene que venir después. Si viene al revés, es un reflejo.</div>
<h2>Compruébalo</h2>
<p>Gira la L con el pie a la derecha un cuarto de vuelta en el sentido de las agujas del reloj: la columna queda tumbada y el pie apunta ahora hacia abajo desde su extremo izquierdo. Léela con la regla: primero el lado largo y después el pie, en el mismo sentido que antes. La versión reflejada se lee al revés en cualquier posición, así que ningún giro la arregla.</p>
<h2>¿Por qué practicar?</h2>
<p>En 1971, Shepard y Metzler demostraron que resolvemos estos puzles girando la figura mentalmente: cuanto más girada está, más tardamos. Un metaanálisis de 217 estudios de entrenamiento publicado en 2013 por Uttal y sus colegas concluyó que las habilidades espaciales mejoran con la práctica y que la mejora suele durar y extenderse a tareas no entrenadas.</p>
<h2>Una rutina de tres minutos</h2>
<p>Haz diez ejercicios al día, busca acertar ocho y solo entonces súbeles la dificultad: ángulos mayores, dos movimientos seguidos o una tercera dimensión. Así está construido el bloque Plano de Hinton Method.</p>
"""}},
    {"id": "hinton",
     "en": {"slug": "charles-hinton-tesseract",
            "title": "Charles Hinton, the man who coined the word ‘tesseract’",
            "desc": "The Victorian mathematician who tried to teach people to imagine the fourth dimension with coloured cubes, and what his method still offers today.",
            "body": """
<p class="kicker">History · 5 min read</p>
<h1>Charles Hinton, the man who coined the word ‘tesseract’</h1>
<p class="lede">Long before films and comics made the tesseract famous, a Victorian schoolmaster was trying to teach ordinary people to imagine it, using a box of coloured cubes.</p>
<h2>Who he was</h2>
<p>Charles Howard Hinton (1853–1907) was a British mathematician and science-fiction writer. He married Mary Ellen Boole, daughter of the logician George Boole, and taught in England, Japan and the United States, including at Princeton. He also designed a gunpowder-powered baseball pitching machine for the Princeton team in 1897.</p>
<h2>The word and the method</h2>
<p>Hinton is credited with the first use of the word <i>tesseract</i>, in his 1888 book <i>A New Era of Thought</i>. In the second part of the book he set out a system of coloured cubes: each colour stood for a part of a four-dimensional figure, and by memorising how the cubes fitted together and practising turning them in imagination, the reader could build up a picture of the hypercube one piece at a time. He returned to the idea in <i>The Fourth Dimension</i> (1904).</p>
<div class="rule"><b>Hinton’s idea in one line</b>Don’t try to see the whole thing. Learn its parts by name, learn how they connect, and practise moving them until the whole appears by itself.</div>
<h2>Does it work?</h2>
<p>Nobody can promise you a vision of four-dimensional space. What Hinton’s approach does offer is a sound way of learning anything spatial: small steps, named parts, repetition and gradual difficulty. Hinton Method turns that idea into short sessions, starting with flat shapes and cubes before you ever meet the tesseract.</p>
<p class="small">Read Hinton in the original: <a href="https://www.gutenberg.org/ebooks/60607">A New Era of Thought on Project Gutenberg</a>.</p>
"""},
     "es": {"slug": "charles-hinton-teseracto",
            "title": "Charles Hinton, el hombre que inventó la palabra «teseracto»",
            "desc": "El matemático victoriano que quiso enseñar a imaginar la cuarta dimensión con cubos de colores, y lo que su método aún ofrece hoy.",
            "body": """
<p class="kicker">Historia · 5 min de lectura</p>
<h1>Charles Hinton, el hombre que inventó la palabra «teseracto»</h1>
<p class="lede">Mucho antes de que el cine y los cómics hicieran famoso el teseracto, un profesor victoriano intentaba enseñar a la gente corriente a imaginarlo con una caja de cubos de colores.</p>
<h2>Quién fue</h2>
<p>Charles Howard Hinton (1853–1907) fue un matemático británico y autor de ciencia ficción. Se casó con Mary Ellen Boole, hija del lógico George Boole, y enseñó en Inglaterra, Japón y Estados Unidos, entre otros sitios en Princeton. También diseñó en 1897 una máquina lanzadora de pelotas de béisbol, impulsada con pólvora, para el equipo de Princeton.</p>
<h2>La palabra y el método</h2>
<p>A Hinton se le atribuye el primer uso de la palabra <i>tesseract</i> (teseracto), en su libro de 1888 <i>A New Era of Thought</i>. En la segunda parte propuso un sistema de cubos de colores: cada color representaba una parte de una figura de cuatro dimensiones y, memorizando cómo encajaban los cubos y practicando a girarlos con la imaginación, el lector podía formarse una imagen del hipercubo pieza a pieza. Volvió sobre la idea en <i>The Fourth Dimension</i> (1904).</p>
<div class="rule"><b>La idea de Hinton en una línea</b>No intentes verlo todo a la vez. Aprende sus partes por su nombre, aprende cómo se conectan y practica a moverlas hasta que el conjunto aparezca solo.</div>
<h2>¿Funciona?</h2>
<p>Nadie puede prometerte una visión del espacio de cuatro dimensiones. Lo que sí ofrece el enfoque de Hinton es una buena forma de aprender cualquier cosa espacial: pasos pequeños, partes con nombre, repetición y dificultad gradual. Hinton Method convierte esa idea en sesiones cortas, empezando por figuras planas y cubos antes de llegar al teseracto.</p>
<p class="small">Lee a Hinton en el original (en inglés): <a href="https://www.gutenberg.org/ebooks/60607">A New Era of Thought en el Proyecto Gutenberg</a>.</p>
"""}},
]

# ------------------------------------------------------------------ inicio
HOME = {
    "en": {
        "title": "Hinton Method · Spatial puzzles from 2D to the fourth dimension",
        "desc": "Train your spatial thinking with short geometry puzzles: flat shapes, 3D blocks and the four-dimensional tesseract, using Charles Hinton’s 1888 method. Free on iPhone and iPad.",
        "faq": [
            ("Is Hinton Method free?", "Yes. The 16 levels of Plane and Space, two samples from every phase (Hyperspace included) and the basic tesseract explorer are free. <b>Atlas 4D</b> unlocks the eight full Hyperspace levels with a one-time purchase ({price}). No subscription."),
            ("Do I need an account?", "No. Everything works offline and without an account. An optional account (18+) lets you sync your training between devices."),
            ("Do I need to be good at maths?", "No. There are no formulas: you look, turn and choose. Each step starts easy and only opens the next one when you get 8 out of 10 right."),
            ("Which devices?", "iPhone and iPad with iOS 15 or later. There is also a free version you can play in your browser."),
            ("Is it in other languages?", "English and Spanish."),
        ],
        "body": """
<div class="wrap"><div class="hero">
<div><p class="kicker">Geometry puzzles · from 2D to 4D</p>
<h1>Train your spatial thinking. Explore the fourth dimension.</h1>
<p class="lede">Short visual puzzles that take you from flat shapes to 3D to the tesseract, using the method Charles Hinton invented in 1888. Three minutes a day.</p>
<div class="cta">{btn:web-hero}<a class="btn alt" href="{web}">Try it in your browser</a></div>
<p class="small">Free · 16 levels · no account · works offline · iPhone &amp; iPad</p></div>
<div class="phone"><img src="{asset}shot-home{shot}.jpg" alt="Hinton Method home screen: One shape. One turn. A new way to see." width="645" height="1398"></div>
</div></div>

<div class="wrap"><section id="how"><p class="kicker">How it works</p><h2>Three worlds, one step at a time</h2>
<p class="lede">Each world has eight steps. A step opens when you get eight out of ten right, so the difficulty always matches you.</p>
<div class="grid3">
<div class="card"><div class="phone"><img src="{asset}shot-challenge{shot}.jpg" alt="2D rotation puzzle" loading="lazy"></div><p class="tag">2D · PLANE</p><h3>Turn and mirror</h3><p>Rotations, reflections, angles and folded paper. Is it turned, or is it a mirror image?</p></div>
<div class="card"><div class="phone"><img src="{asset}shot-space{shot}.jpg" alt="3D view-from-above puzzle" loading="lazy"></div><p class="tag">3D · SPACE</p><h3>See around corners</h3><p>Views from above, hidden cubes, nets and cross-sections. Build the block in your head.</p></div>
<div class="card"><div class="phone"><img src="{asset}shot-hyper{shot}.jpg" alt="4D tesseract projection puzzle" loading="lazy"></div><p class="tag">4D · HYPERSPACE</p><h3>Meet the tesseract</h3><p>Learn the hypercube cell by cell, as Hinton did, and follow it as it turns through the fourth dimension.</p></div>
</div></section>

<section><div class="story">
<div class="phone"><img src="{asset}shot-tesseract{shot}.jpg" alt="Interactive 3D tesseract explorer" loading="lazy"></div>
<div><p class="kicker">The idea behind it</p><h2>In 1888, a schoolmaster taught himself to imagine 4D</h2>
<p>Charles Howard Hinton coined the word <i>tesseract</i>. He didn’t try to draw the hypercube: he learned it piece by piece with coloured cubes and practised turning it in his head.</p>
<p>Hinton Method brings his idea to your phone, preceded by the 2D and 3D training that makes it possible.</p>
<p><a href="{up}learn/charles-hinton-tesseract.html">Read Hinton’s story →</a></p></div>
</div></section>

<section><p class="kicker">Price</p><h2>Start free. Unlock 4D once.</h2><div class="price">
<div class="card"><p class="tag">FREE</p><ul><li>16 levels of Plane and Space</li><li>Two samples from every phase, 4D included</li><li>Basic tesseract explorer</li><li>Daily challenge and streak</li><li>No account, works offline</li></ul></div>
<div class="card paid"><p class="tag">ATLAS 4D · ONE-TIME {price}</p><ul><li>All eight Hyperspace levels</li><li>Hinton’s method, cell by cell</li><li>Yours for good: no subscription</li></ul><p>{btn:web-price|Get Hinton Method}</p></div>
</div></section>

<section class="learn"><p class="kicker">Learn</p><h2>Guides</h2><div class="grid3">{cards}</div></section>

<section><p class="kicker">FAQ</p><h2>Questions</h2>{faq}
<div class="cta" style="margin-top:30px">{btn:web-faq}</div></section></div>
"""},
    "es": {
        "title": "Hinton Method · Puzles espaciales del plano a la cuarta dimensión",
        "desc": "Entrena tu pensamiento espacial con puzles geométricos breves: figuras planas, bloques en 3D y el teseracto de cuatro dimensiones, con el método de Charles Hinton de 1888. Gratis en iPhone y iPad.",
        "faq": [
            ("¿Hinton Method es gratis?", "Sí. Los 16 niveles de Plano y Espacio, dos muestras de cada fase (Hiperespacio incluido) y el explorador básico del teseracto son gratis. <b>Atlas 4D</b> desbloquea los ocho niveles completos de Hiperespacio con una compra única ({price}). Sin suscripción."),
            ("¿Necesito una cuenta?", "No. Todo funciona sin conexión y sin cuenta. Una cuenta opcional (mayores de 18) sincroniza tu entrenamiento entre dispositivos."),
            ("¿Tengo que saber matemáticas?", "No. No hay fórmulas: miras, giras y eliges. Cada peldaño empieza fácil y solo abre el siguiente cuando aciertas 8 de 10."),
            ("¿En qué dispositivos?", "iPhone y iPad con iOS 15 o posterior. También hay una versión gratuita para jugar en el navegador."),
            ("¿En qué idiomas está?", "Español e inglés."),
        ],
        "body": """
<div class="wrap"><div class="hero">
<div><p class="kicker">Puzles geométricos · del 2D al 4D</p>
<h1>Entrena tu mente espacial. Explora la cuarta dimensión.</h1>
<p class="lede">Puzles visuales breves que te llevan de las figuras planas al 3D y al teseracto, con el método que Charles Hinton inventó en 1888. Tres minutos al día.</p>
<div class="cta">{btn:web-hero}<a class="btn alt" href="{web}">Pruébala en el navegador</a></div>
<p class="small">Gratis · 16 niveles · sin cuenta · sin conexión · iPhone y iPad</p></div>
<div class="phone"><img src="{asset}shot-home{shot}.jpg" alt="Pantalla de inicio de Hinton Method: Una figura. Un giro. Otra forma de mirar." width="645" height="1398"></div>
</div></div>

<div class="wrap"><section id="how"><p class="kicker">Cómo funciona</p><h2>Tres mundos, peldaño a peldaño</h2>
<p class="lede">Cada mundo tiene ocho peldaños. Un peldaño se abre cuando aciertas ocho de diez, así que la dificultad siempre va contigo.</p>
<div class="grid3">
<div class="card"><div class="phone"><img src="{asset}shot-challenge{shot}.jpg" alt="Puzle de rotación en 2D" loading="lazy"></div><p class="tag">2D · PLANO</p><h3>Girar y reflejar</h3><p>Giros, simetrías, ángulos y papel plegado. ¿Está girada o es su reflejo?</p></div>
<div class="card"><div class="phone"><img src="{asset}shot-space{shot}.jpg" alt="Puzle 3D de vista desde arriba" loading="lazy"></div><p class="tag">3D · ESPACIO</p><h3>Ver lo que no se ve</h3><p>Vistas desde arriba, cubos ocultos, desarrollos y secciones. Construye el bloque en tu cabeza.</p></div>
<div class="card"><div class="phone"><img src="{asset}shot-hyper{shot}.jpg" alt="Puzle de proyección del teseracto en 4D" loading="lazy"></div><p class="tag">4D · HIPERESPACIO</p><h3>Conoce el teseracto</h3><p>Aprende el hipercubo celda a celda, como Hinton, y síguelo mientras gira a través de la cuarta dimensión.</p></div>
</div></section>

<section><div class="story">
<div class="phone"><img src="{asset}shot-tesseract{shot}.jpg" alt="Explorador 3D interactivo del teseracto" loading="lazy"></div>
<div><p class="kicker">La idea de fondo</p><h2>En 1888, un profesor aprendió a imaginar la cuarta dimensión</h2>
<p>Charles Howard Hinton inventó la palabra <i>teseracto</i>. No intentó dibujar el hipercubo: lo aprendió pieza a pieza con cubos de colores y practicó a girarlo mentalmente.</p>
<p>Hinton Method lleva su idea a tu móvil, precedida del entrenamiento en 2D y 3D que la hace posible.</p>
<p><a href="{up}learn/charles-hinton-teseracto.html">Lee la historia de Hinton →</a></p></div>
</div></section>

<section><p class="kicker">Precio</p><h2>Empieza gratis. Desbloquea el 4D una sola vez.</h2><div class="price">
<div class="card"><p class="tag">GRATIS</p><ul><li>16 niveles de Plano y Espacio</li><li>Dos muestras de cada fase, 4D incluido</li><li>Explorador básico del teseracto</li><li>Reto diario y racha</li><li>Sin cuenta y sin conexión</li></ul></div>
<div class="card paid"><p class="tag">ATLAS 4D · PAGO ÚNICO {price}</p><ul><li>Los ocho niveles de Hiperespacio</li><li>El método de Hinton, celda a celda</li><li>Para siempre: sin suscripción</li></ul><p>{btn:web-price|Consigue Hinton Method}</p></div>
</div></section>

<section class="learn"><p class="kicker">Aprende</p><h2>Guías</h2><div class="grid3">{cards}</div></section>

<section><p class="kicker">Preguntas</p><h2>Preguntas frecuentes</h2>{faq}
<div class="cta" style="margin-top:30px">{btn:web-faq}</div></section></div>
"""},
}

# ------------------------------------------------------------------ soporte, privacidad, prensa
PAGES = {
    "support": {
        "en": {"title": "Support · Hinton Method", "desc": "Help and contact for the Hinton Method app.", "gc_on": "", "gc_off": "",
               "body": """<article><h1>Support</h1>
<p>Write to <a href="mailto:{support}">{support}</a>. Tell us your device, iOS version and what happened. Please never send a password.</p>
<h2>Common questions</h2>
<p><b>I bought Atlas 4D on another device.</b> Sign in with the same Apple Account; if 4D is still locked, write to us.</p>
<p><b>How do I delete my account?</b> In the app: Profile › Sync your progress › Delete account. Training without an account stays on your device only.</p>
<p><b>A level seems too hard.</b> Each step opens with 8 out of 10. Use the hints and the worked examples; they never count against you.</p></article>"""},
        "es": {"title": "Soporte · Hinton Method", "desc": "Ayuda y contacto de la app Hinton Method.", "gc_on": "", "gc_off": "",
               "body": """<article><h1>Soporte</h1>
<p>Escribe a <a href="mailto:{support}">{support}</a>. Cuéntanos tu dispositivo, la versión de iOS y qué ha pasado. No envíes nunca una contraseña.</p>
<h2>Preguntas habituales</h2>
<p><b>Compré Atlas 4D en otro dispositivo.</b> Usa la misma cuenta de Apple; si el 4D sigue bloqueado, escríbenos.</p>
<p><b>¿Cómo borro mi cuenta?</b> En la app: Perfil › Sincronizar progreso › Eliminar cuenta. El entrenamiento sin cuenta se guarda solo en tu dispositivo.</p>
<p><b>Un nivel me parece demasiado difícil.</b> Cada peldaño se abre con 8 de 10. Usa las pistas y los ejemplos resueltos: nunca cuentan en tu contra.</p></article>"""},
    },
    "privacy": {
        "en": {"title": "Privacy · Hinton Method", "desc": "Privacy policy for the Hinton Method website.",
               "gc_on": "This website counts visits with GoatCounter, which does not use cookies and does not collect personal data. ",
               "gc_off": "This website does not use cookies or analytics. ",
               "body": """<article><h1>Privacy</h1><p class="small">Last updated: {today}</p>
<p>{gc_line}It is hosted on GitHub Pages; GitHub may log technical request data such as your IP address for security.</p>
<p>The app has its own privacy policy, which explains how optional accounts and sync work: <a href="{app_privacy}">Hinton Method app privacy policy</a>.</p>
<p>Questions: <a href="mailto:{support}">{support}</a>.</p></article>"""},
        "es": {"title": "Privacidad · Hinton Method", "desc": "Política de privacidad de la web de Hinton Method.",
               "gc_on": "Esta web cuenta las visitas con GoatCounter, que no usa cookies ni recoge datos personales. ",
               "gc_off": "Esta web no usa cookies ni analítica. ",
               "body": """<article><h1>Privacidad</h1><p class="small">Última actualización: {today}</p>
<p>{gc_line}Está alojada en GitHub Pages; GitHub puede registrar datos técnicos de las peticiones, como tu dirección IP, por motivos de seguridad.</p>
<p>La app tiene su propia política de privacidad, que explica cómo funcionan la cuenta opcional y la sincronización: <a href="{app_privacy}">política de privacidad de la app Hinton Method</a>.</p>
<p>Dudas: <a href="mailto:{support}">{support}</a>.</p></article>"""},
    },
    "press": {
        "en": {"title": "Press kit · Hinton Method", "desc": "Facts, screenshots and icon for writing about Hinton Method.", "gc_on": "", "gc_off": "",
               "body": """<article><h1>Press kit</h1>
<table>
<tr><td>Name</td><td>Hinton Method</td></tr>
<tr><td>One line</td><td>A geometry puzzle game that takes you from flat shapes to 3D to the fourth dimension, in three-minute sessions.</td></tr>
<tr><td>Platform</td><td>iPhone and iPad (iOS 15+); free browser version</td></tr>
<tr><td>Price</td><td>Free; Atlas 4D one-time purchase ({price})</td></tr>
<tr><td>Languages</td><td>English, Spanish</td></tr>
<tr><td>Developer</td><td>Javier Gonzalez, independent developer, Spain</td></tr>
<tr><td>App Store</td><td><a href="{store:prensa}">apps.apple.com/app/id{app_id}</a></td></tr>
<tr><td>Contact</td><td><a href="mailto:{support}">{support}</a></td></tr>
</table>
<h2>Story</h2><p>In 1888 Charles Howard Hinton coined the word “tesseract” and proposed learning the four-dimensional hypercube with coloured cubes, part by part. Hinton Method turns that idea into short daily puzzles, with 2D and 3D training first.</p>
<h2>Download</h2><p><a href="{asset}hinton-method-press-kit.zip">Icon and screenshots in English and Spanish (zip)</a></p></article>"""},
        "es": {"title": "Prensa · Hinton Method", "desc": "Datos, capturas e icono para escribir sobre Hinton Method.", "gc_on": "", "gc_off": "",
               "body": """<article><h1>Kit de prensa</h1>
<table>
<tr><td>Nombre</td><td>Hinton Method</td></tr>
<tr><td>En una frase</td><td>Un juego de puzles geométricos que te lleva del plano al 3D y a la cuarta dimensión, en sesiones de tres minutos.</td></tr>
<tr><td>Plataforma</td><td>iPhone y iPad (iOS 15+); versión gratuita en el navegador</td></tr>
<tr><td>Precio</td><td>Gratis; compra única Atlas 4D ({price})</td></tr>
<tr><td>Idiomas</td><td>Español, inglés</td></tr>
<tr><td>Desarrollador</td><td>Javier Gonzalez, desarrollador independiente, España</td></tr>
<tr><td>App Store</td><td><a href="{store:prensa}">apps.apple.com/es/app/id{app_id}</a></td></tr>
<tr><td>Contacto</td><td><a href="mailto:{support}">{support}</a></td></tr>
</table>
<h2>La historia</h2><p>En 1888, Charles Howard Hinton inventó la palabra «teseracto» y propuso aprender el hipercubo de cuatro dimensiones con cubos de colores, parte a parte. Hinton Method convierte esa idea en puzles diarios breves, con entrenamiento previo en 2D y 3D.</p>
<h2>Descargas</h2><p><a href="{asset}hinton-method-press-kit.zip">Icono y capturas en español e inglés (zip)</a></p></article>"""},
    },
}
