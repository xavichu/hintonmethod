"""Vídeo con el teseracto girando de verdad en 4D (rotación + proyección 4D→3D→2D), 1080×1920, 30 fps.
Uso: python3 tesseract_video.py [--frames]
"""
import os, sys, itertools, subprocess, math
import numpy as np
from PIL import Image, ImageDraw
import video_make as vm
import video_audio as va
from scipy.io import wavfile

W, H, FPS = vm.W, vm.H, vm.FPS
BROWN, GREEN = (178, 104, 52), (95, 122, 74)
AMBER_HL = (232, 150, 40)
OUT = vm.OUT

V = np.array(list(itertools.product([-1, 1], repeat=4)), float)          # 16 vértices (x, y, z, w)
E = [(i, j) for i in range(16) for j in range(i + 1, 16) if np.sum(V[i] != V[j]) == 1]
assert len(V) == 16 and len(E) == 32
AXIS = [int(np.nonzero(V[i] != V[j])[0][0]) for i, j in E]                # eje de cada arista (3 = w)

def rot(a, b, t):
    m = np.eye(4); c, s = math.cos(t), math.sin(t)
    m[a, a] = c; m[a, b] = -s; m[b, a] = s; m[b, b] = c
    return m

SCALE = [1.0]
def project(P, d4=5.0, d3=7.0, scale=None):
    scale = SCALE[0] if scale is None else scale
    k4 = d4 / (d4 - P[:, 3])                     # 4D → 3D (perspectiva desde la cuarta dimensión)
    Q = P[:, :3] * k4[:, None]
    k3 = d3 / (d3 - Q[:, 2])                     # 3D → 2D
    return Q[:, :2] * k3[:, None] * scale, Q[:, 2], P[:, 3]

SS = 2                                           # supermuestreo para líneas suaves
BOX = 860
def draw_tesseract(M, highlight_w=False):
    P = V @ M.T
    xy, z, w = project(P)
    im = Image.new('RGBA', (BOX * SS, BOX * SS), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = BOX * SS / 2
    order = sorted(range(len(E)), key=lambda k: z[E[k][0]] + z[E[k][1]])   # de atrás hacia delante
    for k in order:
        i, j = E[k]
        depth = (z[i] + z[j]) / 2
        width = int((7 + 4 * depth) * SS)
        col = GREEN if AXIS[k] == 3 else BROWN
        if highlight_w and AXIS[k] != 3:
            col = BROWN if V[i, 3] + V[j, 3] > 0 else AMBER_HL                  # el cubo que empezó dentro, resaltado
        d.line([(c + xy[i, 0] * SS, c - xy[i, 1] * SS), (c + xy[j, 0] * SS, c - xy[j, 1] * SS)], fill=col + (255,), width=max(2 * SS, width))
    for i in np.argsort(z):
        r = (11 + 4 * z[i]) * SS
        x, y = c + xy[i, 0] * SS, c - xy[i, 1] * SS
        d.ellipse([x - r, y - r, x + r, y + r], fill=(35, 26, 18, 255))
    return im.resize((BOX, BOX), Image.LANCZOS)

def ease(t):
    t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)

# guion: (inicio, fin, texto grande, texto acento)
CAPS = [
    (0.2, 4.6, 'This is a tesseract.', 'A 4D cube, turning for real.'),
    (4.8, 11.6, 'Watch the small cube…', '…turn into the big one.'),
    (11.8, 18.6, 'Nothing breaks. Nothing passes through.', 'It’s the shadow of a 4D rotation.'),
    (18.8, 24.0, 'In 1888, Charles Hinton learned', 'to picture this, cube by cube.'),
]
DUR = 24.0
TAG = '=THE FOURTH DIMENSION'

def matrix(t):
    base = rot(0, 2, 0.35 + 0.18 * t) @ rot(1, 2, -0.42)                    # vista 3D que gira despacio
    if t < 4.8:
        a4 = 0.0
    elif t < 11.8:
        a4 = math.pi * ease((t - 5.2) / 6.0)                                 # giro XW de 180°: w → −w, interior ↔ exterior
    else:
        a4 = math.pi + 0.55 * (t - 11.8)                                 # giro continuo XW + ZW
    m4 = rot(0, 3, a4)
    if t >= 11.8:
        m4 = m4 @ rot(2, 3, 0.35 * (t - 11.8))
    return base @ m4

_cache = {}
def cap(text, size, color, bold=True):
    k = (text, size, color, bold)
    if k not in _cache:
        _cache[k] = vm.render_text(text, size, color, bold)
    return _cache[k]

def frame(t, bg, hdr):
    fr = bg.copy()
    fr.alpha_composite(hdr, (0, 200))
    tes = draw_tesseract(matrix(t), highlight_w=4.8 <= t < 12.4)
    fr.alpha_composite(tes, ((W - BOX) // 2, 600))
    for a, b, big, acc in CAPS:
        if a - 0.01 <= t <= b:
            al = min(ease((t - a) / 0.4), ease((b - t) / 0.3))
            for img, y in ((cap(big, 66, vm.INK), 340), (cap(acc, 54, vm.AMBER, False), 340 + cap(big, 66, vm.INK).height + 14)):
                tmp = img.copy(); tmp.putalpha(tmp.getchannel('A').point(lambda v, al=al: int(v * al)))
                fr.alpha_composite(tmp, ((W - img.width) // 2, y + int((1 - al) * 20)))
    d = ImageDraw.Draw(fr)
    p = t / (DUR + 5.0)
    d.rounded_rectangle([vm.MARGIN, 1560, W - vm.MARGIN, 1568], radius=4, fill=(216, 198, 168, 255))
    d.rounded_rectangle([vm.MARGIN, 1560, vm.MARGIN + int((W - 2 * vm.MARGIN) * p), 1568], radius=4, fill=vm.AMBER + (255,))
    return fr.convert('RGB')

def fit_scale():
    r = 0.0
    for i in range(0, int(DUR * FPS), 3):
        xy, _, _ = project(V @ matrix(i / FPS).T, scale=1.0)
        r = max(r, float(np.abs(xy).max()))
    SCALE[0] = (BOX / 2 - 30) / r

def build(frames_only=False):
    fit_scale()
    vm.BG = vm.background()
    bg = vm.BG.convert('RGBA'); hdr = vm.header(TAG)
    os.makedirs(OUT, exist_ok=True)
    if frames_only:
        for t in (2.0, 5.5, 8.5, 11.5, 15.0, 21.0):
            frame(t, bg, hdr).save(f'{OUT}/tes-{t:04.1f}.jpg', quality=85)
        return
    vm.BRAND.update(name='Hinton Method', motto='Learn to picture the fourth dimension.',
                    tagline='Spatial puzzles from 2D to 4D', cta='Search “Hinton Method” on the App Store')
    total = DUR + 5.0
    tmp = f'{OUT}/tesseract-turn.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
    n = int(DUR * FPS)
    for i in range(n):
        p.stdin.write(frame(i / FPS, bg, hdr).tobytes())
    end = vm.layout(vm.end_card())
    for fr in vm.scene_frames(end, 5.0, TAG, DUR / total, 1.0, fade_out=False):
        p.stdin.write(fr.tobytes())
    p.stdin.close(); assert p.wait() == 0
    # sonido: música original + «whoosh» en cada cambio de texto
    bgm = va.music(total); fx = np.zeros_like(bgm)
    for a, *_ in CAPS[1:] + [(DUR, None, None, None)]:
        va.add(fx, va.whoosh(), a - 0.15, 0.2)
    for _, t0, _ in vm.end_card():
        va.add(fx, va.pop(), DUR + t0 + 0.05, 0.16)
    fade = np.ones_like(bgm); fi, fo = int(0.6 * va.SR), int(1.5 * va.SR)
    fade[:fi] = np.linspace(0, 1, fi); fade[-fo:] = np.linspace(1, 0, fo)
    mix = bgm * fade + fx; mix = mix / (np.max(np.abs(mix)) + 1e-9) * 0.85
    wav = f'{OUT}/tesseract-turn.wav'
    wavfile.write(wav, va.SR, (np.stack([mix, mix], 1) * 32767).astype(np.int16))
    final = f'{OUT}/hinton-tesseract-turn.mp4'
    r = subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                        '-c:a', 'aac', '-b:a', '160k', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-shortest', '-movflags', '+faststart', final + '.tmp.mp4'])
    if r.returncode == 0:
        os.replace(final + '.tmp.mp4', final)

if __name__ == '__main__':
    build('--frames' in sys.argv)
