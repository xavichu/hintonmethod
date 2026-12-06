"""Animaciones 4D reales (tanda 2): rotaciones calculadas y proyectadas fotograma a fotograma, 1080×1920, 30 fps.
Cada texto que afirma algo geométrico se comprueba con asserts sobre las matrices al importar el módulo.
Uso: python3 tesseract_anims.py [slug ...] [--frames]   (sin slugs: todas)
Salida: $VIDEO_OUT/hinton-anim-<slug>.mp4 (con música) y .txt con el texto del post.
"""
import os, sys, math, itertools, subprocess
import numpy as np
from PIL import Image, ImageDraw
from scipy.io import wavfile
import video_make as vm
import video_audio as va
from tesseract_video import V, E, AXIS, rot, ease, BROWN, GREEN
AMBER_HL = (240, 112, 16)                      # naranja vivo para la celda que se sigue

W, H, FPS = vm.W, vm.H, vm.FPS
OUT = vm.OUT
SS = 2
DOT = (35, 26, 18)
CAP_Y = 340
BOXW = 940

# ------------------------------------------------------------------ geometría común
def project(P, d4=5.0, d3=7.0):
    """4D → 3D (perspectiva desde w) → 2D (perspectiva desde z). Devuelve xy y profundidad z."""
    k4 = d4 / (d4 - P[:, 3])
    Q = P[:, :3] * k4[:, None]
    k3 = d3 / (d3 - Q[:, 2])
    return Q[:, :2] * k3[:, None], Q[:, 2]

def is_view(M):
    """Una «vista 3D» no toca la coordenada w."""
    return np.allclose(M[3], [0, 0, 0, 1]) and np.allclose(M[:, 3], [0, 0, 0, 1])

def fixed_dim(M):
    """Dimensión del subespacio de puntos que la matriz deja quietos."""
    return int(M.shape[0] - np.linalg.matrix_rank(M - np.eye(M.shape[0]), tol=1e-9))

V3 = np.array(list(itertools.product([-1, 1], repeat=3)), float)
E3 = [(i, j) for i in range(8) for j in range(i + 1, 8) if np.sum(V3[i] != V3[j]) == 1]
CUBE4 = np.hstack([V3, np.zeros((8, 1))])          # cubo 3D metido en 4D con w = 0
assert len(E3) == 12

def render(P, edges, colors, scale, box, d4=5.0, d3=7.0, center=(0.0, 0.0), dots=True, lw=1.0, on_top=(), extra=()):
    """Dibuja aristas de puntos 4D proyectados. colors[k]: color de la arista k. extra: [(p4, q4, rgb, ancho)]."""
    bw, bh = box
    xy, z = project(P, d4, d3)
    xy = (xy - np.array(center)) * scale
    im = Image.new('RGBA', (bw * SS, bh * SS), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx, cy = bw * SS / 2, bh * SS / 2
    pt = lambda q: (cx + q[0] * SS, cy - q[1] * SS)
    for p, q, rgb, wd in extra:
        a, _ = project(np.array([p, q], float), d4, d3); a = (a - np.array(center)) * scale
        d.line([pt(a[0]), pt(a[1])], fill=rgb + (255,), width=int(wd * SS))
    hl = {k for k in range(len(edges)) if colors[k] == AMBER_HL} | set(on_top)
    order = sorted(range(len(edges)), key=lambda k: (k in hl, z[edges[k][0]] + z[edges[k][1]]))
    for k in order:
        i, j = edges[k]
        depth = (z[i] + z[j]) / 2
        width = max(2 * SS, int((7 + 4 * depth) * SS * lw * (1.45 if k in hl else 1.0)))
        d.line([pt(xy[i]), pt(xy[j])], fill=colors[k] + (255,), width=width)
    if dots:
        for i in np.argsort(z):
            r = (11 + 4 * z[i]) * SS * lw
            x, y = pt(xy[i])
            d.ellipse([x - r, y - r, x + r, y + r], fill=DOT + (255,))
    return im.resize((bw, bh), Image.LANCZOS)

def fit(points_at, times, box, margin=34, **kw):
    """Escala para que la figura quepa en la caja durante toda la animación."""
    r = 1e-9
    for t in times:
        xy, _ = project(points_at(t), **kw)
        r = max(r, float(np.abs(xy[:, 0]).max()) / (box[0] / 2 - margin), float(np.abs(xy[:, 1]).max()) / (box[1] / 2 - margin))
    return 1.0 / r

def tess_colors(hl=None):
    """Aristas del teseracto: verdes las que van en la dirección w; hl(i, j) → color resaltado o None."""
    out = []
    for k, (i, j) in enumerate(E):
        c = GREEN if AXIS[k] == 3 else BROWN
        if hl:
            c = hl(i, j) or c
        out.append(c)
    return out

def phase(t, a, b):
    return ease((t - a) / (b - a))

# ------------------------------------------------------------------ 1. Follow the orange cube (plano XW)
def view_a(t):
    return rot(0, 2, 0.35 + 0.22 * math.sin(0.3 * t)) @ rot(1, 2, -0.42)      # la vista solo se balancea: izquierda y derecha no se intercambian

def a4_follow(t):
    if t < 4.6: return 0.0
    if t < 11.2: return math.pi / 2 * phase(t, 4.8, 8.8)
    if t < 17.8: return math.pi / 2 + math.pi / 2 * phase(t, 11.4, 15.4)
    return math.pi + 0.5 * (t - 17.8)

CELL_X = V[:, 0] == 1                                   # la celda x = +1: uno de los 8 cubos
assert CELL_X.sum() == 8 and len({(k, s) for k in range(4) for s in (-1, 1)}) == 8
R90, R180 = rot(0, 3, math.pi / 2), rot(0, 3, math.pi)
assert np.allclose((V @ R90.T)[CELL_X, 3], 1)           # un cuarto de vuelta en XW: x = +1 pasa a w = +1 …
k4 = lambda w: 5.0 / (5.0 - w)
assert k4(1) > k4(-1)                                   # … y w = +1 es el cubo exterior (el grande en la proyección)
assert np.allclose((V @ R180.T)[CELL_X, 0], -1)         # media vuelta: x → −x, al lado opuesto
assert np.allclose(R180, np.diag([-1, 1, 1, -1]))       # 180° en XW: x → −x y w → −w
for t in np.arange(0, 24, 0.5):
    assert is_view(view_a(t))                           # la vista 3D no cambia w

def _screen_x(t):
    xy, _ = project(V @ (view_a(t) @ rot(0, 3, a4_follow(t))).T)
    return float(xy[CELL_X, 0].mean())
assert _screen_x(2.0) > 0.3 and _screen_x(16.5) < -0.3            # en pantalla: empieza a la derecha y acaba en el lado opuesto
xy9, _ = project(V @ (view_a(10.0) @ rot(0, 3, a4_follow(10.0))).T)
assert np.abs(xy9[CELL_X]).max() >= np.abs(xy9).max() - 1e-9        # a los 10 s el naranja es el cubo exterior

def draw_follow(t, box):
    M = view_a(t) @ rot(0, 3, a4_follow(t))
    hl = lambda i, j: AMBER_HL if CELL_X[i] and CELL_X[j] else None
    cols = tess_colors(hl)
    top = [k for k, (i, j) in enumerate(E) if CELL_X[i] and CELL_X[j]]
    return render(V @ M.T, E, cols, SC['follow'], box, on_top=top)

# ------------------------------------------------------------------ 2. Two rotations at once (XW + YZ)
BASE_B = rot(0, 2, 0.55) @ rot(1, 2, -0.40)
T1, T2 = 6.4, 13.0
def m_two(t):
    a = 0.9 * max(0.0, t - T1)
    b = 0.7 * max(0.0, t - T2)
    return BASE_B @ rot(0, 3, a) @ rot(1, 2, b)

R3 = rot(0, 2, 1.0)[:3, :3]
assert fixed_dim(R3) == 1 and np.allclose(R3 @ [0, 1, 0], [0, 1, 0])        # en 3D: queda quieto un eje (la recta y)
assert fixed_dim(rot(0, 3, 1.0)) == 2                                         # en 4D, giro XW: queda quieto un plano (YZ)
assert np.allclose(rot(0, 3, 1.0) @ [0, 1, 0, 0], [0, 1, 0, 0]) and np.allclose(rot(0, 3, 1.0) @ [0, 0, 1, 0], [0, 0, 1, 0])
D = rot(0, 3, 0.9 * (16 - T1)) @ rot(1, 2, 0.7 * (16 - T2))
assert fixed_dim(D) == 0                                                      # dos planos a la vez: solo el centro queda quieto
J = np.zeros((4, 4)); J[0, 3], J[3, 0], J[1, 2], J[2, 1] = -0.9, 0.9, -0.7, 0.7
assert abs(np.linalg.det(J)) > 1e-6                                           # velocidad de giro sin eje: ningún punto ≠ 0 está quieto
assert fixed_dim(rot(0, 3, 0.9) @ rot(1, 2, 0.7)) == 0

def draw_two(t, box):
    if t < T1 + 0.2:
        M = BASE_B @ rot(0, 2, 1.1 * t)
        cube = render(CUBE4 @ M.T, E3, [BROWN] * 12, SC['two-cube'], box,
                      extra=[((0, -1.9, 0, 0) @ BASE_B.T, (0, 1.9, 0, 0) @ BASE_B.T, GREEN, 6)])
        if t < T1 - 0.2:
            return cube
    inner = lambda i, j: AMBER_HL if V[i, 3] < 0 and V[j, 3] < 0 and AXIS[E.index((i, j))] != 3 else None
    tes = render(V @ m_two(t).T, E, tess_colors(inner), SC['two'], box)
    if t < T1 + 0.2:
        a = (t - (T1 - 0.2)) / 0.4
        return Image.blend(cube, tes, max(0.0, min(1.0, a)))
    return tes

# ------------------------------------------------------------------ 3. Flatland: el cubo y su sombra, el teseracto y la suya
BASE_C = rot(0, 2, 0.5) @ rot(1, 2, -0.42)
C1, C2 = 10.4, 20.8
def xz_angle(t):
    return math.pi * phase(t, 5.0, 9.8) if t < C2 else math.pi + 0.6 * (t - C2)
def xw_angle(t):
    return math.pi * phase(t, 15.6, 20.4) if t < C2 else math.pi + 0.6 * (t - C2)

assert np.allclose(rot(0, 2, math.pi), np.diag([-1, 1, -1, 1]))              # 180° en XZ: z → −z (atrás ↔ delante)
assert 4 / (4 - 1) > 4 / (4 + 1)                                               # en perspectiva, la cara de delante se ve más grande
assert np.allclose(rot(0, 3, math.pi), np.diag([-1, 1, 1, -1]))              # 180° en XW: w → −w (dentro ↔ fuera)
assert is_view(BASE_C)
BACK = CUBE4[:, 2] < 0
def cube_cols():
    return [AMBER_HL if BACK[i] and BACK[j] else BROWN for i, j in E3]
INNER = V[:, 3] < 0
def inner_cols():
    return tess_colors(lambda i, j: AMBER_HL if INNER[i] and INNER[j] else None)

def draw_flat(t, box):
    bw, bh = box
    if t < C1:
        return render(CUBE4 @ rot(0, 2, xz_angle(t)).T, E3, cube_cols(), SC['flat-cube'], box, d3=4.0)
    if t < C2:
        return render(V @ (BASE_C @ rot(0, 3, xw_angle(t))).T, E, inner_cols(), SC['flat-tes'], box)
    half = (bw // 2, bh)
    im = Image.new('RGBA', box, (0, 0, 0, 0))
    a = render(CUBE4 @ rot(0, 2, xz_angle(t)).T, E3, cube_cols(), SC['flat-cube-s'], half, d3=4.0, lw=0.7)
    b = render(V @ (BASE_C @ rot(0, 3, xw_angle(t))).T, E, inner_cols(), SC['flat-tes-s'], half, lw=0.7)
    al = phase(t, C2, C2 + 0.4)
    for img, x in ((a, 0), (b, bw // 2)):
        img.putalpha(img.getchannel('A').point(lambda v, al=al: int(v * al)))
        im.alpha_composite(img, (x, 0))
    return im

# ------------------------------------------------------------------ 4. El teseracto se pliega desde su cruz de 8 cubos
# Celda central: w = −1 (en la red, el cubo [−1,1]^3). Seis cubos pegados a sus caras y un octavo bajo el de abajo (eje −y).
CUBE_FACES = [tuple(i for i in range(8) if V3[i, k] == s) for k in range(3) for s in (-1, 1)]
assert len(CUBE_FACES) == 6 and all(len(f) == 4 for f in CUBE_FACES)

def net_cells(th):
    """Devuelve 8 arrays (8×4) con los vértices de cada cubo para un ángulo de plegado th (0 = cruz plana, π/2 = teseracto)."""
    cells = [np.hstack([V3, -np.ones((8, 1))])]
    c, s = math.cos(th), math.sin(th)
    for k in range(3):
        for sg in (-1, 1):
            P = np.zeros((8, 4))
            for n, v in enumerate(V3):
                u = (v[k] * sg + 1)                     # distancia a la bisagra (0..2) dentro del cubo
                p = np.array([v[0], v[1], v[2], -1.0])
                p[k] = sg * (1 + u * c); p[3] = -1 + u * s
                P[n] = p
            cells.append(P)
    # el octavo cubo cuelga del de abajo (−y): segunda bisagra, girada otra vez th
    c2, s2 = math.cos(2 * th), math.sin(2 * th)
    P = np.zeros((8, 4))
    for n, v in enumerate(V3):
        u = v[1] * -1 + 1                               # 0..2 desde la segunda bisagra
        h = np.array([v[0], -1 - 2 * c, v[2], -1 + 2 * s])
        P[n] = h + u * np.array([0, -c2, 0, s2])
    cells.append(P)
    return cells

def faces_of(cells):
    out = []
    for P in cells:
        for f in CUBE_FACES:
            out.append(frozenset(tuple(np.round(P[i], 6)) for i in f))
    return out

flat, folded = net_cells(0.0), net_cells(math.pi / 2)
assert len(flat) == 8 and all(np.allclose(P[:, 3], -1) for P in flat)        # la cruz plana: 8 cubos en un mismo espacio 3D
centres = {tuple(np.round(P[:, :3].mean(0), 6)) for P in flat}
assert len(centres) == 8                                                     # sin solaparse
fv = {tuple(np.round(p, 6)) for P in folded for p in P}
assert fv == {tuple(map(float, v)) for v in V}                               # plegada: exactamente los 16 vértices del teseracto
cellset = {frozenset(tuple(np.round(p, 6)) for p in P) for P in folded}
assert len(cellset) == 8                                                     # y sus 8 celdas distintas
fs = faces_of(folded)
assert len(set(fs)) == 24 and all(fs.count(f) == 2 for f in set(fs))         # 48 caras → 24 cuadrados, cada uno compartido: sin huecos
for th in np.linspace(0, math.pi / 2, 7):                                    # cada cubo sigue siendo un cubo de arista 2 mientras se pliega
    for P in net_cells(th):
        for i, j in E3:
            assert abs(np.linalg.norm(P[i] - P[j]) - 2) < 1e-9

def fold_angle(t):
    if t < 4.7: return 0.0
    if t < 17.6: return math.pi / 2 * phase(t, 4.9, 11.6)
    return math.pi / 2 * (1 - phase(t, 17.8, 23.0))

def view_d(t):
    return rot(0, 2, 0.45 + 0.35 * math.sin(0.22 * t)) @ rot(1, 2, -0.30)
assert all(is_view(view_d(t)) for t in range(25))

NET_E = [(c * 8 + i, c * 8 + j) for c in range(8) for i, j in E3]
NET_COL = [AMBER_HL if c == 0 else (GREEN if c == 7 else BROWN) for c in range(8) for _ in E3]

def unfold_points(t):
    P = np.vstack(net_cells(fold_angle(t)))
    return P @ view_d(t).T

def draw_unfold(t, box):
    P = unfold_points(t)
    xy, _ = project(P)
    ctr = ((xy[:, 0].max() + xy[:, 0].min()) / 2, (xy[:, 1].max() + xy[:, 1].min()) / 2)
    q = xy - np.array(ctr)
    fit_t = 1.0 / max(float(np.abs(q[:, 0]).max()) / (box[0] / 2 - 30), float(np.abs(q[:, 1]).max()) / (box[1] / 2 - 30))
    return render(P, NET_E, NET_COL, min(fit_t, SC['unfold-max']), box, center=ctr, dots=False, lw=0.8)

# ------------------------------------------------------------------ guiones
TAGS4 = '#tesseract #fourthdimension #4d #geometry #mindblown'
CTA = 'Search “Hinton Method” on the App Store (free on iPhone & iPad).'
ANIMS = {
    'follow-the-orange-cube': dict(
        dur=24.0, tag='=FOLLOW THE ORANGE CUBE', draw=draw_follow,
        caps=[(0.2, 4.4, 'Follow the orange cube.', 'It’s one of the 8 cubes of a tesseract.'),
              (4.6, 11.0, 'A quarter turn through 4D…', '…and it becomes the big outer cube.'),
              (11.2, 17.6, 'Another quarter turn…', '…and it’s on the opposite side.'),
              (17.8, 24.0, 'It never bent or broke.', 'It only turned through the 4th dimension.')],
        post='Follow the orange cube 🟧 One quarter turn through the fourth dimension and it becomes the big outer cube. Did you keep track? Comment 👇 ' + CTA + ' ' + TAGS4),
    'two-rotations': dict(
        dur=24.0, tag='=TWO ROTATIONS AT ONCE', draw=draw_two,
        caps=[(0.2, 6.2, 'In 3D, a cube spins around an axis.', 'The points on the green axis stay still.'),
              (6.6, 12.8, 'In 4D, a shape turns in a plane.', 'A whole plane of points stays still.'),
              (13.2, 18.6, 'Or in two planes at once.', 'Now only the centre stays still.'),
              (18.8, 24.0, 'No axis at all.', 'A turn that only exists in 4D.')],
        post='In 4D a shape can turn in two planes at once, with no axis at all 🤯 Can you picture it? Tell us in the comments 👇 ' + CTA + ' ' + TAGS4),
    'flatland-shadow': dict(
        dur=26.0, tag='=ONE DIMENSION UP', draw=draw_flat,
        caps=[(0.2, 4.8, 'A cube, seen straight on:', 'a small square inside a big one.'),
              (5.0, 10.2, 'Turn it through the 3rd dimension…', '…the small square becomes the big one.'),
              (10.4, 15.4, 'Now one dimension up:', 'a small cube inside a big one.'),
              (15.6, 20.6, 'Turn it through the 4th dimension…', '…the small cube becomes the big one.'),
              (20.8, 26.0, 'Same move, one dimension higher.', 'Think by analogy: that’s the key to 4D.')],
        post='A cube’s shadow is a square inside a square. A tesseract’s shadow is a cube inside a cube 🧊 Same turn, one dimension up. Did it click? Comment 👇 ' + CTA + ' ' + TAGS4 + ' #flatland'),
    'tesseract-unfolds': dict(
        dur=24.0, tag='=8 CUBES, ONE TESSERACT', draw=draw_unfold,
        caps=[(0.2, 4.5, 'These are 8 cubes in a cross.', 'Watch them fold.'),
              (4.7, 11.8, 'Each cube turns into the 4th dimension…', '…and they close up into a tesseract.'),
              (12.0, 17.4, 'Every square meets another square.', '8 cubes, 24 squares, no gaps.'),
              (17.6, 24.0, 'Salvador Dalí painted this net', 'in 1954: “Corpus Hypercubus”.')],
        post='8 cubes in a cross fold up into a 4D cube 🧊 Salvador Dalí painted this exact net in 1954. Could you fold it in your head? Comment 👇 ' + CTA + ' ' + TAGS4 + ' #dali #art'),
}

# ------------------------------------------------------------------ composición
_cache = {}
def cap(text, size, color, bold=True):
    k = (text, size, color, bold)
    if k not in _cache:
        _cache[k] = vm.render_text(text, size, color, bold)
    return _cache[k]

def caps_height(a):
    return max(cap(b, 66, vm.INK).height + 14 + cap(c, 54, vm.AMBER, False).height for _, _, b, c in a['caps'])

def box_of(a):
    top = CAP_Y + caps_height(a) + 20
    return (BOXW, vm.BOTTOM - top), top

SC = {}
def fit_all():
    times = lambda a, b: np.arange(a, b, 0.1)
    bx = lambda s: box_of(ANIMS[s])[0]
    b = bx('follow-the-orange-cube')
    SC['follow'] = fit(lambda t: V @ (view_a(t) @ rot(0, 3, a4_follow(t))).T, times(0, 24), b)
    b = bx('two-rotations')
    SC['two-cube'] = fit(lambda t: np.vstack([CUBE4 @ (BASE_B @ rot(0, 2, 1.1 * t)).T, [[0, 1.9, 0, 0] @ BASE_B.T, [0, -1.9, 0, 0] @ BASE_B.T]]), times(0, T1 + 0.2), b) * 0.85
    SC['two'] = fit(lambda t: V @ m_two(t).T, times(T1 - 0.2, 24), b)
    b = bx('flatland-shadow'); half = (b[0] // 2, b[1])
    SC['flat-cube'] = fit(lambda t: CUBE4 @ rot(0, 2, xz_angle(t)).T, times(0, C1), b, d3=4.0) * 0.8
    SC['flat-tes'] = fit(lambda t: V @ (BASE_C @ rot(0, 3, xw_angle(t))).T, times(C1, C2), b)
    SC['flat-cube-s'] = fit(lambda t: CUBE4 @ rot(0, 2, xz_angle(t)).T, times(C2, 26), half, d3=4.0, margin=20) * 0.85
    SC['flat-tes-s'] = fit(lambda t: V @ (BASE_C @ rot(0, 3, xw_angle(t))).T, times(C2, 26), half, margin=20)
    b = bx('tesseract-unfolds')
    SC['unfold-max'] = 0.8 * fit(lambda t: V @ view_d(t).T, times(0, 24), b)     # el teseracto plegado, algo más pequeño que en los otros vídeos
    r = 0.0
    for t in times(0, 24):
        xy, _ = project(unfold_points(t))
        ctr = np.array([(xy[:, 0].max() + xy[:, 0].min()) / 2, (xy[:, 1].max() + xy[:, 1].min()) / 2])
        q = xy - ctr
        r = max(r, float(np.abs(q[:, 0]).max()) / (b[0] / 2 - 30), float(np.abs(q[:, 1]).max()) / (b[1] / 2 - 30))
    SC['unfold'] = 1.0 / r

def frame(a, t, bg, hdr):
    fr = bg.copy()
    fr.alpha_composite(hdr, (0, 200))
    box, top = box_of(a)
    fig = a['draw'](t, box)
    fr.alpha_composite(fig, ((W - box[0]) // 2, top))
    for s, e, big, acc in a['caps']:
        if s - 0.01 <= t <= e:
            al = min(ease((t - s) / 0.4), ease((e - t) / 0.3)) if e < a['dur'] else ease((t - s) / 0.4)
            b1, b2 = cap(big, 66, vm.INK), cap(acc, 54, vm.AMBER, False)
            for img, y in ((b1, CAP_Y), (b2, CAP_Y + b1.height + 14)):
                tmp = img.copy(); tmp.putalpha(tmp.getchannel('A').point(lambda v, al=al: int(v * al)))
                fr.alpha_composite(tmp, ((W - img.width) // 2, y + int((1 - al) * 20)))
    d = ImageDraw.Draw(fr)
    p = t / (a['dur'] + 5.0)
    d.rounded_rectangle([vm.MARGIN, 1560, W - vm.MARGIN, 1568], radius=4, fill=(216, 198, 168, 255))
    d.rounded_rectangle([vm.MARGIN, 1560, vm.MARGIN + int((W - 2 * vm.MARGIN) * p), 1568], radius=4, fill=vm.AMBER + (255,))
    return fr.convert('RGB')

def check_layout(slug):
    a = ANIMS[slug]
    box, top = box_of(a)
    assert top + box[1] <= vm.BOTTOM and CAP_Y >= vm.TOP, slug
    for _, _, b, c in a['caps']:
        assert cap(b, 66, vm.INK).width <= W - 2 * vm.MARGIN + 8 and cap(c, 54, vm.AMBER, False).width <= W - 2 * vm.MARGIN + 8
    for s, e, *_ in a['caps']:
        assert 0 <= s < e <= a['dur']
    return box, top

def build(slug, frames_only=False):
    a = ANIMS[slug]
    check_layout(slug)
    if vm.BG is None:
        vm.BG = vm.background()
    bg = vm.BG.convert('RGBA'); hdr = vm.header(a['tag'])
    os.makedirs(OUT, exist_ok=True)
    if frames_only:
        for s, e, *_ in a['caps']:
            for t in (s + 0.6, (s + e) / 2, e - 0.35):
                frame(a, t, bg, hdr).save(f'{OUT}/{slug}-{t:04.1f}.jpg', quality=85)
        return
    vm.BRAND.update(name='Hinton Method', motto='Learn to picture the fourth dimension.',
                    tagline='Spatial puzzles from 2D to 4D', cta='Search “Hinton Method” on the App Store')
    dur = a['dur']; total = dur + 5.0
    tmp = f'{OUT}/{slug}.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
    for i in range(int(dur * FPS)):
        p.stdin.write(frame(a, i / FPS, bg, hdr).tobytes())
    end = vm.layout(vm.end_card())
    for fr in vm.scene_frames(end, 5.0, a['tag'], dur / total, 1.0, fade_out=False):
        p.stdin.write(fr.tobytes())
    p.stdin.close(); assert p.wait() == 0
    bgm = va.music(total); fx = np.zeros_like(bgm)
    for s, *_ in a['caps'][1:] + [(dur,)]:
        va.add(fx, va.whoosh(), s - 0.15, 0.2)
    for _, t0, _ in vm.end_card():
        va.add(fx, va.pop(), dur + t0 + 0.05, 0.16)
    fade = np.ones_like(bgm); fi, fo = int(0.6 * va.SR), int(1.5 * va.SR)
    fade[:fi] = np.linspace(0, 1, fi); fade[-fo:] = np.linspace(1, 0, fo)
    mix = bgm * fade + fx; mix = mix / (np.max(np.abs(mix)) + 1e-9) * 0.85
    wav = f'{OUT}/{slug}.wav'
    wavfile.write(wav, va.SR, (np.stack([mix, mix], 1) * 32767).astype(np.int16))
    final = f'{OUT}/hinton-anim-{slug}.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-c:a', 'aac', '-b:a', '160k', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-shortest', '-movflags', '+faststart',
                    final + '.tmp.mp4'], check=True)
    os.replace(final + '.tmp.mp4', final)
    os.remove(tmp)
    with open(f'{OUT}/hinton-anim-{slug}.txt', 'w', encoding='utf-8') as fh:
        fh.write(a['post'] + '\n')

fit_all()

if __name__ == '__main__':
    args = [x for x in sys.argv[1:] if not x.startswith('--')]
    for s in (args or ANIMS):
        print('▶', s, flush=True)
        build(s, '--frames' in sys.argv)
