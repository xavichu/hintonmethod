"""Vídeos verticales cortos (9:16, sin voz, texto animado) para dar a conocer una app.
Edita BRAND y VIDEOS. Fuentes: Inter (apt install fonts-inter). Capturas de la app en LISTING.
Uso: python3 make.py [slug ...] [--frames]   (--frames: solo dibuja fotogramas de muestra)
"""
import os, sys, subprocess
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
BG1, BG2 = (245, 234, 216), (233, 218, 194)
INK, AMBER, MUTED, RED, GREEN = (35, 26, 18), (139, 69, 19), (107, 91, 75), (178, 60, 40), (95, 122, 74)
FB = '/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf'
FM = '/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf'
# ---- Marca: cámbialo para cada app ----
BRAND = dict(
    name='Hinton Method',
    motto='Train your spatial thinking.',
    tagline='Puzzles from 2D to the fourth dimension',
    cta='Search “Hinton Method” on the App Store',
    icon=os.environ.get('APP_ICON', 'icon-1024.png'),
    series='HINTON METHOD',
    prefix='hinton',
)
ICON = BRAND['icon']
TOP, BOTTOM = 330, 1480          # zona segura para Reels/TikTok/Shorts
MARGIN = 90
OUT = os.environ.get('VIDEO_OUT', 'out')

_font_cache = {}
def font(path, size):
    k = (path, size)
    if k not in _font_cache:
        _font_cache[k] = ImageFont.truetype(path, size)
    return _font_cache[k]

def background():
    im = Image.new('RGB', (W, H))
    d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip(BG1, BG2)))
    return im

BG = None

def wrap(text, f, maxw):
    words, lines, cur = text.split(' '), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if f.getlength(t) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

def render_text(text, size=64, color=INK, bold=True, maxw=W - 2 * MARGIN, gap=1.22):
    f = font(FB if bold else FM, size)
    text = text.replace(' €', '\u00a0€').replace(' %', '\u00a0%').replace('App Store', 'App\u00a0Store')
    lines = wrap(text, f, maxw)
    lh = int(size * gap)
    w = int(max(f.getlength(l) for l in lines)) + 8
    im = Image.new('RGBA', (w, lh * len(lines) + int(size * 0.3)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        x = (w - f.getlength(l)) / 2
        d.text((x, i * lh), l, font=f, fill=color)
    return im

def render_pow(parts, size=84, color=INK):
    """parts: lista de (texto, 'b'|'s') base o superíndice."""
    fb, fs = font(FB, size), font(FB, int(size * 0.58))
    wtot = sum((fb if k == 'b' else fs).getlength(t) for t, k in parts) + 8
    im = Image.new('RGBA', (int(wtot), int(size * 1.6)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x = 0
    for t, k in parts:
        f = fb if k == 'b' else fs
        y = int(size * 0.36) if k == 'b' else 0
        d.text((x, y), t, font=f, fill=color)
        x += f.getlength(t)
    return im

def render_box(lines, size=58, color=INK, accent=AMBER):
    """Recuadro de «Regla»."""
    inner = [render_text(t, size, c, b) for t, c, b in lines]
    pad = 44
    w = W - 2 * MARGIN
    h = sum(i.height for i in inner) + pad * 2 + 18 * (len(inner) - 1)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=36, fill=(236, 223, 200, 255), outline=accent + (255,), width=4)
    y = pad
    for i in inner:
        im.alpha_composite(i, ((w - i.width) // 2, y))
        y += i.height + 18
    return im

def end_card():
    icon = Image.open(ICON).convert('RGBA').resize((300, 300), Image.LANCZOS)
    m = Image.new('L', (300, 300), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, 299, 299], radius=68, fill=255)
    icon.putalpha(m)
    return [
        (icon, 0.0, 50),
        (render_text(BRAND['name'], 120, INK), 0.25, 20),
        (render_text(BRAND['motto'], 50, AMBER, False), 0.5, 60),
        (render_text(BRAND['tagline'], 46, MUTED, False), 0.8, 50),
        (render_text(BRAND['cta'], 52, INK), 1.1, 0),
    ]

def layout(elems):
    """elems: (img, t_aparicion, espacio_despues). Devuelve posiciones centradas en la zona segura."""
    total = sum(e[0].height + e[2] for e in elems) - elems[-1][2]
    y = TOP + max(0, (BOTTOM - TOP - total) // 2)
    out = []
    for img, t, sp in elems:
        out.append((img, t, ((W - img.width) // 2, y)))
        y += img.height + sp
    return out

def header(tag):
    f = font(FB, 38)
    im = Image.new('RGBA', (W, 120), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    txt = tag[1:] if tag.startswith('=') else BRAND['series'] + ' · ' + tag.upper()
    w = f.getlength(txt) + 60
    x0 = (W - w) / 2
    d.rounded_rectangle([x0, 20, x0 + w, 92], radius=36, fill=AMBER + (255,))
    d.text((x0 + 30, 34), txt, font=f, fill=(245, 234, 216))
    return im

def ease(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3

def scene_frames(placed, dur, tag, progress0, progress1, fade_out=True):
    hdr = header(tag)
    n = int(round(dur * FPS))
    for i in range(n):
        t = i / FPS
        fr = BG.copy().convert('RGBA')
        fr.alpha_composite(hdr, (0, 200))
        for img, t0, (x, y) in placed:
            a = ease((t - t0) / 0.45)
            if a <= 0:
                continue
            dy = int((1 - a) * 40)
            if a < 1:
                tmp = img.copy()
                al = tmp.getchannel('A').point(lambda v, a=a: int(v * a))
                tmp.putalpha(al)
                fr.alpha_composite(tmp, (x, y + dy))
            else:
                fr.alpha_composite(img, (x, y))
        # barra de progreso
        p = progress0 + (progress1 - progress0) * (i / n)
        d = ImageDraw.Draw(fr)
        d.rounded_rectangle([MARGIN, 1560, W - MARGIN, 1568], radius=4, fill=(216, 198, 168, 255))
        d.rounded_rectangle([MARGIN, 1560, MARGIN + int((W - 2 * MARGIN) * p), 1568], radius=4, fill=AMBER + (255,))
        if fade_out and t > dur - 0.3:
            k = (dur - t) / 0.3
            fr = Image.blend(BG.convert('RGBA'), fr, max(0.0, k))
        yield fr.convert('RGB')

LISTING = os.environ.get('APP_SCREENSHOTS', 'screenshots')  # carpeta con capturas de la app
def phone(name, h=860):
    if not os.path.exists(os.path.join(LISTING, name)):
        return render_text(f'[falta captura {name}]', 48, MUTED, False)
    """Captura del App Store con esquinas redondeadas y borde fino."""
    im = Image.open(os.path.join(LISTING, name)).convert('RGBA')
    w = int(im.width * h / im.height)
    im = im.resize((w, h), Image.LANCZOS)
    r = int(w * 0.11)
    mask = Image.new('L', (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, w - 1, h - 1], radius=r, fill=255)
    im.putalpha(mask)
    out = Image.new('RGBA', (w + 16, h + 16), (0, 0, 0, 0))
    ImageDraw.Draw(out).rounded_rectangle([0, 0, w + 15, h + 15], radius=r + 8, fill=(35, 26, 18, 255))
    out.alpha_composite(im, (8, 8))
    return out

def T(text, size=64, color=INK, bold=True):
    return render_text(text, size, color, bold)

# ---------------------------------------------------------------- guiones
VIDEOS = {
 'launch': dict(tag='=NOW ON THE APP STORE', scenes=[
    (3.8, [(T('Can you picture the fourth dimension?', 92), 0.1, 50), (T('In 1888, Charles Hinton taught himself to.', 62, AMBER), 1.2, 0)]),
    (4.2, [(T('Start flat:', 66, MUTED, False), 0.0, 14), (T('turned, or mirrored?', 72), 0.2, 36), (phone('challenge.png', 940), 0.5, 0)]),
    (4.2, [(T('Then go 3D:', 66, MUTED, False), 0.0, 14), (T('see the block from above', 72), 0.2, 36), (phone('space.png', 940), 0.5, 0)]),
    (4.6, [(T('Then meet', 66, MUTED, False), 0.0, 14), (T('the tesseract', 84, AMBER), 0.2, 36), (phone('tesseract.png', 940), 0.5, 0)]),
    (4.4, [(render_box([('FREE ON iPHONE & iPAD', AMBER, True), ('16 levels · no account · offline', INK, True), ('Three minutes a day', AMBER, True)], 58), 0.0, 0)]),
 ], post='Can you picture the fourth dimension? 🧊 In 1888, Charles Hinton coined the word “tesseract” and trained himself to imagine it. Hinton Method turns his idea into 3-minute puzzles: 2D → 3D → 4D. Free on iPhone & iPad — search “Hinton Method” on the App Store. #tesseract #fourthdimension #puzzle #brainteaser #spatialreasoning'),
}

def build(slug, frames_only=False):
    v = VIDEOS[slug]
    scenes = [(d, layout(e)) for d, e in v['scenes']] + [(5.0, layout(end_card()))]
    total = sum(d for d, _ in scenes)
    os.makedirs(OUT, exist_ok=True)
    if frames_only:
        acc = 0
        for i, (d, placed) in enumerate(scenes):
            frames = list(scene_frames(placed, d, v['tag'], acc / total, (acc + d) / total, fade_out=False))
            frames[-1].save(f'{OUT}/{slug}-s{i}.jpg', quality=85)
            acc += d
        return
    tmp = f'{OUT}/{slug}.tmp.mp4'
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-f', 'lavfi', '-t', str(total), '-i', 'anullsrc=r=44100:cl=stereo',
           '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-shortest', '-movflags', '+faststart', tmp]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    acc = 0
    for i, (d, placed) in enumerate(scenes):
        last = i == len(scenes) - 1
        for fr in scene_frames(placed, d, v['tag'], acc / total, (acc + d) / total, fade_out=not last):
            p.stdin.write(fr.tobytes())
        acc += d
    p.stdin.close()
    if p.wait() == 0:
        os.replace(tmp, f"{OUT}/{BRAND['prefix']}-{slug}.mp4")
    with open(f"{OUT}/{BRAND['prefix']}-{slug}.txt", 'w') as fh:
        fh.write(v['post'] + '\n')

if __name__ == '__main__':
    BG = background()
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    for s in (args or VIDEOS):
        build(s, '--frames' in sys.argv)
