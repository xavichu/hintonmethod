"""Vídeos-reto diarios de Hinton Method (inglés). Cada puzle se dibuja y se comprueba con código.
Uso: python3 puzzles.py [slug ...] [--frames]   (sin slugs: todos)
"""
import os, sys, itertools
from PIL import Image, ImageDraw
import video_make as vm
from video_make import T, render_box, INK, AMBER, MUTED, GREEN, RED, W, font, FB

TILE = (190, 120, 70)      # color de las piezas (como en la app)
CARD = (236, 223, 200)
LINE = (216, 198, 168)

# ------------------------------------------------------------- poliominós
def norm(cells):
    mx = min(x for x, y in cells); my = min(y for x, y in cells)
    return tuple(sorted((x - mx, y - my) for x, y in cells))

def rot(cells, k=1):          # 90° en el sentido de las agujas del reloj (y hacia abajo)
    for _ in range(k % 4):
        cells = [(-y, x) for x, y in cells]
    return norm(cells)

def mirror(cells):
    return norm([(-x, y) for x, y in cells])

def rotations(cells):
    return {rot(cells, k) for k in range(4)}

def draw_cells(cells, s=56, color=TILE, labels=None):
    cells = norm(cells)
    w = (max(x for x, y in cells) + 1) * s; h = (max(y for x, y in cells) + 1) * s
    im = Image.new('RGBA', (w + 4, h + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, (x, y) in enumerate(cells):
        d.rounded_rectangle([x * s + 2, y * s + 2, x * s + s - 2, y * s + s - 2], radius=8, fill=color + (255,))
        if labels:
            f = font(FB, int(s * 0.5)); t = labels[(x, y)]
            d.text((x * s + s / 2 - f.getlength(t) / 2, y * s + s * 0.2), t, font=f, fill=(245, 234, 216))
    return im

def card(content, label, w=420, h=250, state=None):
    """Tarjeta de opción. state: None, 'ok' (verde) o 'dim' (atenuada)."""
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    outline = GREEN if state == 'ok' else LINE
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=28, fill=CARD + (255,), outline=outline + (255,), width=8 if state == 'ok' else 3)
    d.text((24, 16), label, font=font(FB, 40), fill=(GREEN if state == 'ok' else MUTED))
    c = content.copy()
    if c.width > w - 80 or c.height > h - 70:
        k = min((w - 80) / c.width, (h - 70) / c.height); c = c.resize((int(c.width * k), int(c.height * k)), Image.LANCZOS)
    if state == 'dim':
        c.putalpha(c.getchannel('A').point(lambda v: v * 35 // 100))
    im.alpha_composite(c, ((w - c.width) // 2, 40 + (h - 40 - c.height) // 2))
    return im

def grid(options, correct=None, w=420, h=250, gap=30):
    h = OPT_H.get('h', h)
    out = Image.new('RGBA', (2 * w + gap, 2 * h + gap), (0, 0, 0, 0))
    for i, c in enumerate(options):
        st = None if correct is None else ('ok' if i == correct else 'dim')
        out.alpha_composite(card(c, 'ABCD'[i], w, h, st), ((i % 2) * (w + gap), (i // 2) * (h + gap)))
    return out

def text_opt(t, size=96):
    return T(t, size, INK)

# ------------------------------------------------------------- cubo plegado (comprobación de redes)
# Caras: 0 abajo, 1 arriba, 2 norte, 3 sur, 4 oeste, 5 este. Rodar el cubo sobre la red.
ROLL = {(1, 0): {0: 4, 4: 1, 1: 5, 5: 0, 2: 2, 3: 3},   # al este: la cara oeste pasa abajo
        (-1, 0): {0: 5, 5: 1, 1: 4, 4: 0, 2: 2, 3: 3},
        (0, 1): {0: 2, 2: 1, 1: 3, 3: 0, 4: 4, 5: 5},   # al sur (y hacia abajo)
        (0, -1): {0: 3, 3: 1, 1: 2, 2: 0, 4: 4, 5: 5}}

def fold(cells):
    """Devuelve {celda: cara del cubo} o None si no se pliega en un cubo."""
    cells = set(cells); start = min(cells)
    # orient[f] = qué cara del cubo ocupa la posición f; empezamos con la identidad
    seen = {start: tuple(range(6))}; stack = [start]
    while stack:
        c = stack.pop(); o = seen[c]
        for dxy, m in ROLL.items():
            n = (c[0] + dxy[0], c[1] + dxy[1])
            if n in cells and n not in seen:
                no = [None] * 6
                for pos, newpos in m.items():
                    no[newpos] = o[pos]
                seen[n] = tuple(no); stack.append(n)
    downs = {c: o[0] for c, o in seen.items()}
    return downs if len(set(downs.values())) == 6 and len(downs) == 6 else None

OPP = {0: 1, 1: 0, 2: 3, 3: 2, 4: 5, 5: 4}

# ------------------------------------------------------------- teseracto
def tesseract(size=360, color=TILE):
    im = Image.new('RGBA', (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def cube(c, r):
        o = r * 0.45
        f = [(c - r, c - r + o * 0.4), (c + r - o * 0.6, c - r + o * 0.4), (c + r - o * 0.6, c + r), (c - r, c + r)]
        b = [(x + o * 0.6, y - o * 0.4) for x, y in f]
        return f, b
    s = size / 2
    outer = cube(s, size * 0.42); inner = cube(s, size * 0.18)
    pts = []
    for f, b in (outer, inner):
        for q in (f, b):
            d.line(q + [q[0]], fill=color + (255,), width=5)
        for p, q in zip(f, b):
            d.line([p, q], fill=color + (255,), width=5)
        pts += f + b
    green = (95, 122, 74, 255)
    for p, q in zip(outer[0] + outer[1], inner[0] + inner[1]):
        d.line([p, q], fill=green, width=4)
    for x, y in pts:
        d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=INK + (255,))
    return im

# ------------------------------------------------------------- guiones
OPT_H = {}
TAGS = '#puzzle #brainteaser #spatialreasoning #iqtest #geometry'
CTA_POST = 'Train your spatial thinking 3 minutes a day: search “Hinton Method” on the App Store (free on iPhone & iPad).'
PUZZLES = {}

def puzzle(slug, n, question, figure, options, correct, why, rule, post_hook, extra_tags='', opt_h=250, answer_figure=None, q_size=72):
    assert 0 <= correct < 4
    OPT_H['h'] = opt_h
    q = [(T(question, q_size), 0.1, 30)]
    if figure is not None:
        q.append((figure, 0.5, 34))
    q += [(grid(options), 0.9, 24), (T('Pause and think…', 46, MUTED, False), 1.6, 0)]
    a = [(T(f'Answer: {"ABCD"[correct]}', 92, GREEN), 0.0, 30)]
    fa = answer_figure if answer_figure is not None else figure
    if fa is not None:
        a.append((fa, 0.0, 34))
    a += [(grid(options, correct), 0.2, 24), (T(why, 50, INK, False), 0.6, 0)]
    PUZZLES[slug] = dict(tag=f'=DAILY PUZZLE #{n}', scenes=[(6.5, q), (5.5, a), (5.0, [(render_box(rule, 58), 0.0, 0)])],
                         post=f'{post_hook} Comment your answer before the reveal 👇 {CTA_POST} {TAGS} {extra_tags}'.strip())

# 1. ¿Girada o reflejada?  L con el pie a la derecha
L = [(0, 0), (0, 1), (0, 2), (1, 2)]
opts = [mirror(rot(L, 1)), rot(L, 1), mirror(L), mirror(rot(L, 2))]
assert sum(o in rotations(L) for o in opts) == 1 and opts[1] in rotations(L)
puzzle('turned-or-mirrored', 1, 'Which one is the same shape, only turned?', draw_cells(L, 70),
       [draw_cells(o, 50) for o in opts], 1,
       'A, C and D are mirror images: no turn can make them.',
       [('THE RULE', AMBER, True), ('A turn never changes left and right.', INK, True), ('If it needs a flip, it’s a mirror.', AMBER, True)],
       'Turned or mirrored? 90% of people pick a mirror image.')

# 2. Media vuelta: pentominó en P (asimétrico)
P = [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2)]
target = rot(P, 2)
opts = [rot(P, 1), mirror(P), target, mirror(rot(P, 2))]
assert len(set(opts)) == 4 and [o == target for o in opts].count(True) == 1
puzzle('half-turn', 2, 'Turn this shape half a turn. What do you get?', draw_cells(P, 70),
       [draw_cells(o, 50) for o in opts], 2,
       'Half a turn moves the top-left square to the bottom-right.',
       [('THE TRICK', AMBER, True), ('Half a turn = flip top↔bottom AND left↔right.', INK, True), ('Doing only one of them is a mirror.', AMBER, True)],
       'Can you turn it half a turn in your head?')

# 3. ¿Qué red NO forma un cubo?
nets = [
    [(1, 0), (0, 1), (1, 1), (2, 1), (3, 1), (1, 2)],      # cruz latina: sí
    [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1)],      # rectángulo 3×2: no
    [(0, 0), (0, 1), (1, 1), (2, 1), (2, 2), (3, 2)],      # escalera: sí
    [(0, 0), (1, 0), (1, 1), (2, 1), (3, 1), (3, 2)],      # sí
]
valid = [fold(c) is not None for c in nets]
assert valid == [True, False, True, True], valid
puzzle('cube-net', 3, 'Which one will NOT fold into a cube?', None,
       [draw_cells(c, 52) for c in nets], 1,
       'In B, two squares land on the same side and one side is left open.',
       [('THE RULE', AMBER, True), ('A cube net never has a 2×2 block of squares.', INK, True), ('B has two of them.', AMBER, True)],
       'Only one of these is NOT a cube net. Which?', '#cube #maths')

# 4. ¿Qué cara queda enfrente de A?  red en cruz con letras
cross = [(1, 0), (0, 1), (1, 1), (2, 1), (3, 1), (1, 2)]
faces = fold(cross)
letters = dict(zip(sorted(cross, key=lambda c: (c[1], c[0])), 'ABCDEF'))   # A arriba, luego fila central B C D E, F abajo
A_face = faces[[c for c in cross if letters[c] == 'A'][0]]
opp = [letters[c] for c in cross if faces[c] == OPP[A_face]][0]
cand = ['B', 'C', 'E', 'F']
assert opp in cand, opp
correct = cand.index(opp)
puzzle('opposite-face', 4, 'Fold it into a cube. Which face is opposite A?',
       draw_cells(cross, 82, labels=letters), [text_opt(x) for x in cand], correct,
       f'A folds over the top of C… and lands opposite {opp}.',
       [('THE TRICK', AMBER, True), ('In a straight line of three squares,', INK, True), ('the two ends are always opposite.', AMBER, True)],
       'Fold this cube in your head: what is opposite A?', '#cube')

# 5. Aristas del teseracto
def edges(n):  # aristas de un hipercubo n-dimensional
    return n * 2 ** (n - 1)
assert [edges(n) for n in (2, 3, 4)] == [4, 12, 32]
puzzle('tesseract-edges', 5, 'Square: 4 edges. Cube: 12. Tesseract: ?', tesseract(250),
       [text_opt(x) for x in ('16', '24', '32', '48')], 2,
       'Two cubes (12 + 12) plus 8 edges joining their corners.',
       [('THE RULE', AMBER, True), ('Next edges = 2 × old edges + old corners', INK, True), ('2 × 12 + 8 = 32', AMBER, True)],
       'A square has 4 edges, a cube 12. What about the 4D tesseract?', '#tesseract #fourthdimension', opt_h=180)

# 6. Cubos escondidos en el dibujo del teseracto
cells4 = 2 * 4   # celdas cúbicas de un 4-cubo = 2n
assert cells4 == 8
puzzle('hidden-cubes', 6, 'How many cubes hide in this 4D tesseract?', tesseract(300),
       [text_opt(x) for x in ('2', '6', '8', '16')], 2,
       'Inner cube, outer cube, and 6 squashed ones between.',
       [('THE IDEA', AMBER, True), ('A square has 4 sides, a cube has 6 faces,', INK, True), ('a tesseract has 8 cubes.', AMBER, True)],
       'Most people see only 2 cubes here. Look again 👀', '#tesseract #fourthdimension #illusion', opt_h=180)

# 7. Vértices: el doble en cada dimensión
corners = [2 ** n for n in range(1, 5)]
assert corners == [2, 4, 8, 16]
puzzle('tesseract-corners', 7, 'Square: 4 corners. Cube: 8. Tesseract: ?', tesseract(250),
       [text_opt(x) for x in ('10', '12', '16', '24')], 2,
       'Each new dimension copies the shape: twice the corners.',
       [('THE PATTERN', AMBER, True), ('2 → 4 → 8 → 16', INK, True), ('Every dimension doubles the corners.', AMBER, True)],
       'Continue the pattern into the fourth dimension.', '#tesseract #fourthdimension #pattern', opt_h=180)

# ------------------------------------------------------------- tanda 2: secciones y caras (3D y 4D)
import math
import numpy as np

def cube_graph(n):
    """Vértices {−1,1}^n y aristas (pares que difieren en una coordenada)."""
    Vn = [tuple(v) for v in itertools.product([-1, 1], repeat=n)]
    En = [(i, j) for i in range(len(Vn)) for j in range(i + 1, len(Vn)) if sum(a != b for a, b in zip(Vn[i], Vn[j])) == 1]
    return Vn, En

def section(n, c):
    """Puntos donde el hiperplano x1+…+xn = c corta el n-cubo [−1,1]^n (vértices incluidos)."""
    Vn, En = cube_graph(n)
    pts = {v for v in Vn if sum(v) == c}
    for i, j in En:
        a, b = sum(Vn[i]), sum(Vn[j])
        if (a - c) * (b - c) < 0:
            t = (c - a) / (b - a)
            pts.add(tuple(round(p + t * (q - p), 9) for p, q in zip(Vn[i], Vn[j])))
    return sorted(pts)

def dists(pts):
    P = np.array(pts, float)
    return sorted(round(float(np.linalg.norm(P[i] - P[j])), 6) for i in range(len(P)) for j in range(i + 1, len(P)))

# cubo cortado por el centro, perpendicular a la diagonal larga → hexágono regular
hexa = section(3, 0)
assert len(hexa) == 6
dh = dists(hexa)
assert dh.count(dh[0]) == 6 and all(abs(np.linalg.norm(p) - math.sqrt(2)) < 1e-9 for p in hexa)   # 6 lados iguales, todos a la misma distancia del centro
assert len(section(3, 2.5)) == 3                       # cerca de una esquina: triángulo
assert len(section(2, 0)) == 2                         # cuadrado: un segmento
# teseracto cortado igual → octaedro regular: 6 vértices, 12 aristas iguales, 3 pares opuestos
octa = section(4, 0)
assert len(octa) == 6 and all(sum(p) == 0 for p in octa)
do = dists(octa)
assert do.count(min(do)) == 12 and do.count(max(do)) == 3 and len(set(do)) == 2
# caras cuadradas del teseracto: grupos de 4 vértices con 2 ejes libres
V4, E4 = cube_graph(4)
squares = {(ax, tuple(v[k] for k in range(4) if k not in ax)) for ax in itertools.combinations(range(4), 2) for v in V4}
assert len(squares) == 24
cells = {(k, s) for k in range(4) for s in (-1, 1)}
assert len(cells) == 8
for ax, fixed in squares:      # cada cuadrado lo comparten exactamente 2 de los 8 cubos
    fix = dict(zip([k for k in range(4) if k not in ax], fixed))
    assert sum(1 for k, sg in cells if k not in ax and fix[k] == sg) == 2
assert 8 * 6 // 2 == 24

VIEW = None
def view_matrix(yaw=-0.62, pitch=0.42):
    cy, sy, cp, sp = math.cos(yaw), math.sin(yaw), math.cos(pitch), math.sin(pitch)
    Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    Rx = np.array([[1, 0, 0], [0, cp, -sp], [0, sp, cp]])
    return Rx @ Ry

def wire(verts, edges, size=300, color=TILE, polys=(), lw=6, yaw=-0.62, pitch=0.42, dots=True, extra_lines=()):
    """Dibujo en alambre (proyección ortogonal) de un sólido 3D. polys: [(puntos3D, rgba)]; extra_lines: [(p, q, rgb, ancho)]."""
    M = view_matrix(yaw, pitch)
    P = np.array(verts, float) @ M.T
    allp = [P] + [np.array(p, float) @ M.T for p, _ in polys]
    r = max(float(np.abs(a[:, :2]).max()) for a in allp)
    k = (size / 2 - 14) / r
    to2 = lambda q: (size / 2 + q[0] * k, size / 2 - q[1] * k)
    im = Image.new('RGBA', (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(im, 'RGBA')
    order = sorted(edges, key=lambda e: P[e[0]][2] + P[e[1]][2])
    back = [e for e in order if P[e[0]][2] + P[e[1]][2] < -1e-6]
    front = [e for e in order if e not in back]
    for i, j in back:
        d.line([to2(P[i]), to2(P[j])], fill=color + (150,), width=max(2, lw - 2))
    for pts, rgba in polys:
        Q = np.array(pts, float) @ M.T
        d.polygon([to2(q) for q in Q], fill=rgba, outline=rgba[:3] + (255,))
    for p, q, rgb, w in extra_lines:
        d.line([to2(np.array(p) @ M.T), to2(np.array(q) @ M.T)], fill=rgb + (255,), width=w)
    for i, j in front:
        d.line([to2(P[i]), to2(P[j])], fill=color + (255,), width=lw)
    if dots:
        for q in P:
            x, y = to2(q); d.ellipse([x - lw, y - lw, x + lw, y + lw], fill=INK + (255,))
    return im

def ordered_polygon(pts):
    """Ordena los puntos de un polígono plano alrededor de su centro."""
    P = np.array(pts, float); c = P.mean(0)
    nrm = np.cross(P[0] - c, P[1] - c)
    if np.linalg.norm(nrm) < 1e-9: nrm = np.cross(P[0] - c, P[2] - c)
    u = (P[0] - c) / np.linalg.norm(P[0] - c); v = np.cross(nrm / np.linalg.norm(nrm), u)
    return [tuple(p) for p in sorted(P, key=lambda p: math.atan2(np.dot(p - c, v), np.dot(p - c, u)))]

V3, E3 = cube_graph(3)
def cube_fig(size=300, cut=False, diagonal=True):
    polys = [(ordered_polygon(hexa), (232, 150, 40, 175))] if cut else []
    lines = [((-1.15, -1.15, -1.15), (1.15, 1.15, 1.15), GREEN, 6)] if diagonal else []
    return wire(V3, E3, size, polys=polys, extra_lines=lines, yaw=0.3, pitch=0.35)

def ngon(n, size=150, color=TILE):
    im = Image.new('RGBA', (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    r = size / 2 - 6; a0 = -math.pi / 2 if n % 2 else -math.pi / 2 + math.pi / n
    d.polygon([(size / 2 + r * math.cos(a0 + 2 * math.pi * i / n), size / 2 + r * math.sin(a0 + 2 * math.pi * i / n)) for i in range(n)],
              fill=color + (255,))
    return im

def solid_opt(name, verts, edges, size=170):
    fig = wire(verts, edges, size, lw=5, dots=False, yaw=-0.5, pitch=0.35)
    lab = T(name, 34, INK, False)
    im = Image.new('RGBA', (max(fig.width, lab.width), fig.height + 6 + lab.height), (0, 0, 0, 0))
    im.alpha_composite(fig, ((im.width - fig.width) // 2, 0)); im.alpha_composite(lab, ((im.width - lab.width) // 2, fig.height + 6))
    return im

def hull_edges(pts):
    """Aristas = pares a la distancia mínima (vale para los sólidos regulares de las opciones)."""
    P = np.array(pts, float); n = len(P)
    D = [[np.linalg.norm(P[i] - P[j]) for j in range(n)] for i in range(n)]
    m = min(D[i][j] for i in range(n) for j in range(i + 1, n))
    return [(i, j) for i in range(n) for j in range(i + 1, n) if abs(D[i][j] - m) < 1e-6]

OCT = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
TET = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
HEXP = [(math.cos(a), h, math.sin(a)) for h in (-0.8, 0.8) for a in [math.pi / 3 * i for i in range(6)]]
HEXP_E = [(i, (i + 1) % 6) for i in range(6)] + [(6 + i, 6 + (i + 1) % 6) for i in range(6)] + [(i, i + 6) for i in range(6)]
assert len(hull_edges(OCT)) == 12 and len(hull_edges(TET)) == 6 and len(HEXP_E) == 18
# las 6 esquinas del corte, vistas en 3D dentro de su hiperplano, son un octaedro (mismas distancias)
B = np.linalg.qr(np.array([[1, -1, 0, 0], [0, 1, -1, 0], [0, 0, 1, -1]], float).T)[0]     # base ortonormal del hiperplano x+y+z+w=0
octa3 = np.array(octa, float) @ B
assert dists(octa3) == do

# 9. Corte de un cubo por el centro
puzzle('cube-slice', 9, 'Slice this cube through its centre, at right angles to the green line. What shape is the cut?',
       cube_fig(250), [ngon(3, 130), ngon(4, 130), ngon(5, 130), ngon(6, 130)], 3,
       'The cut crosses 6 of the 12 edges: a perfect hexagon.',
       [('THE SURPRISE', AMBER, True), ('Near a corner, the cut is a triangle.', INK, True), ('Through the centre, it’s a hexagon.', AMBER, True)],
       'Most people say triangle. Slice a cube in your head 🔪', '#cube #3d', opt_h=190, answer_figure=cube_fig(270, cut=True), q_size=64)

# 11. Caras cuadradas del teseracto
puzzle('tesseract-faces', 11, 'A tesseract is made of 8 cubes. How many square faces does it have?', tesseract(260),
       [text_opt(x) for x in ('16', '24', '32', '48')], 1,
       '8 cubes × 6 faces = 48, but each square is shared by 2 cubes.',
       [('THE TRICK', AMBER, True), ('Count, then remove the double counting:', INK, True), ('48 ÷ 2 = 24 squares', AMBER, True)],
       '48 is the trap. How many squares does a 4D cube have?', '#tesseract #fourthdimension', opt_h=180, q_size=64)

# 13. Corte de un teseracto por el centro
puzzle('tesseract-slice', 13, 'This cut of a cube is a hexagon. Cut a tesseract the same way. What 3D shape do you get?',
       cube_fig(210, cut=True),
       [solid_opt('Cube', V3, E3), solid_opt('Octahedron', OCT, hull_edges(OCT)),
        solid_opt('Tetrahedron', TET, hull_edges(TET)), solid_opt('Hexagonal prism', HEXP, HEXP_E)], 1,
       'The cut passes through 6 corners of the tesseract: an octahedron.',
       [('THE PATTERN', AMBER, True), ('Square → line · Cube → hexagon', INK, True), ('Tesseract → octahedron', AMBER, True)],
       'A cube sliced through the middle gives a hexagon. What does a 4D cube give?', '#tesseract #fourthdimension #octahedron',
       opt_h=250, q_size=60)

vm.BRAND.update(motto='Train this daily, 3 minutes a day.', cta='Search “Hinton Method” on the App Store', prefix='hinton-daily')
vm.VIDEOS.clear(); vm.VIDEOS.update(PUZZLES)

if __name__ == '__main__':
    vm.BG = vm.background()
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    for s in (args or PUZZLES):
        vm.build(s, '--frames' in sys.argv)
    print('opuesta a A:', opp)
