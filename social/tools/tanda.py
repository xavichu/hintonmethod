"""Renderiza una tanda de vídeos y la deja lista para aprobar en un pull request.

Uso (desde la raíz del repo):  python3 social/tools/tanda.py social/tandas/tanda-02.json [--pr N]

Para cada vídeo de la tanda:
  1. lo genera con su generador (las respuestas se comprueban con código al importar puzzles.py),
  2. lo copia a social/tiktok/<archivo>.mp4,
  3. crea una hoja de vista previa (4 fotogramas) en social/tandas/previews/<slug>.jpg,
y reescribe en social/AGENDA.md la sección «## Tanda N …» con estado «PENDIENTE DE APROBACIÓN (PR #N)».
La tarea diaria solo publica lo que está «APROBADO», así que nada sale hasta que se fusiona el PR.
Escribe además social/tandas/out/resumen.md (comentario para el PR).

Formato de la tanda (JSON):
{
  "tanda": 2, "titulo": "Tanda 2 (12–18 dic)",
  "videos": [
    {"fecha": "2026-12-12", "slug": "cube-slice", "n": 8, "generador": "puzzles"},
    {"fecha": "2026-12-13", "slug": "tesseract-turn", "generador": "tesseract",
     "archivo": "extra-tesseract-turn.mp4", "texto": "This is what a 4D cube…"}
  ]
}
- generador «puzzles»: el reto ha de estar definido en puzzles.py; el texto sale de allí salvo que se dé «texto».
- generador «tesseract»: tesseract_video.py; «texto» es obligatorio.
- «archivo» es opcional (por defecto NN-slug.mp4).
"""
import json, os, re, shutil, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
TOOLS = os.path.join(ROOT, 'social', 'tools')
OUT = os.path.join(ROOT, 'social', 'tandas', 'out')          # temporal (no se versiona)
PREV = os.path.join(ROOT, 'social', 'tandas', 'previews')
AGENDA = os.path.join(ROOT, 'social', 'AGENDA.md')
RAW = 'https://github.com/{repo}/raw/{ref}/{path}'


def run(*cmd):
    env = dict(os.environ, VIDEO_OUT=OUT, APP_ICON=os.path.join(TOOLS, 'icon-1024.png'))
    subprocess.run(cmd, cwd=TOOLS, env=env, check=True)


def render(v):
    """Genera el vídeo y devuelve (ruta del mp4, texto aprobable)."""
    g = v['generador']
    if g == 'puzzles':
        run(sys.executable, 'puzzles.py', v['slug'])
        run(sys.executable, 'audio_daily.py', v['slug'])
        mp4 = os.path.join(OUT, f"hinton-daily-{v['slug']}-audio.mp4")
        texto = v.get('texto') or open(os.path.join(OUT, f"hinton-daily-{v['slug']}.txt"), encoding='utf-8').read().strip()
    elif g == 'tesseract':
        if not v.get('texto'):
            sys.exit(f"{v['slug']}: el generador «tesseract» necesita «texto»")
        run(sys.executable, 'tesseract_video.py')
        mp4 = os.path.join(OUT, 'hinton-tesseract-turn.mp4')
        texto = v['texto']
    else:
        sys.exit(f"{v['slug']}: generador desconocido «{g}»")
    if not os.path.exists(mp4):
        sys.exit(f"{v['slug']}: no se generó {mp4}")
    return mp4, texto


def probe(mp4):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=codec_type,width,height',
                        '-of', 'json', mp4], capture_output=True, text=True, check=True)
    j = json.loads(r.stdout)
    vs = [s for s in j['streams'] if s['codec_type'] == 'video'][0]
    audio = any(s['codec_type'] == 'audio' for s in j['streams'])
    return float(j['format']['duration']), vs['width'], vs['height'], audio


def preview(mp4, dur, dest):
    """Hoja con 4 fotogramas (pregunta, respuesta, regla, cierre) a 270×480."""
    ts = [dur * f for f in (0.25, 0.45, 0.68, 0.92)]
    tmp = []
    for i, t in enumerate(ts):
        f = os.path.join(OUT, f'_f{i}.jpg')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{t:.2f}', '-i', mp4, '-frames:v', '1',
                        '-vf', 'scale=270:480', f], check=True)
        tmp.append(f)
    args = ['ffmpeg', '-y', '-loglevel', 'error']
    for f in tmp:
        args += ['-i', f]
    args += ['-filter_complex', 'hstack=inputs=4', '-q:v', '4', dest]
    subprocess.run(args, check=True)


def agenda_section(t, entries, pr):
    estado = f'PENDIENTE DE APROBACIÓN (PR #{pr})' if pr else 'PENDIENTE DE APROBACIÓN'
    out = [f"## {t['titulo']}", '']
    for e in entries:
        n = f"#{e['n']} " if e.get('n') else ''
        out += [f"### {e['fecha']} · {n}{e['slug']}", f"- Archivo: `{e['ruta']}`", f'- Estado: {estado}', '- Texto:', '',
                '```', e['texto'], '```', '']
    return '\n'.join(out)


def update_agenda(t, section):
    s = open(AGENDA, encoding='utf-8').read()
    head = f"## Tanda {t['tanda']} "
    m = re.search(rf'^## Tanda {t["tanda"]}\b.*?(?=^## |\Z)', s, flags=re.S | re.M)
    if m:
        if 'APROBADO' in m.group(0) or 'PUBLICADO' in m.group(0):
            sys.exit(f'La tanda {t["tanda"]} ya tiene vídeos aprobados o publicados en AGENDA.md: no la sobrescribo.')
        s = s[:m.start()] + section + '\n' + s[m.end():]
    else:  # antes de «Vídeos sueltos» (o del registro)
        anchor = re.search(r'^## (Vídeos sueltos|Registro)', s, flags=re.M)
        pos = anchor.start() if anchor else len(s)
        s = s[:pos] + section + '\n' + s[pos:]
    assert head.strip() in s
    open(AGENDA, 'w', encoding='utf-8').write(s)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    pr = None
    if '--pr' in sys.argv:
        pr = sys.argv[sys.argv.index('--pr') + 1]
        args = [a for a in args if a != pr]
    if len(args) != 1:
        sys.exit(__doc__)
    t = json.load(open(args[0], encoding='utf-8'))
    os.makedirs(OUT, exist_ok=True); os.makedirs(PREV, exist_ok=True)
    fechas = [v['fecha'] for v in t['videos']]
    assert len(set(fechas)) == len(fechas), 'hay dos vídeos con la misma fecha'
    repo = os.environ.get('GITHUB_REPOSITORY', 'xavichu/hintonmethod')
    ref = os.environ.get('PREVIEW_REF', 'main')
    entries, rows = [], []
    for v in t['videos']:
        print(f"▶ {v['fecha']} {v['slug']} ({v['generador']})", flush=True)
        mp4, texto = render(v)
        dur, w, h, audio = probe(mp4)
        assert (w, h) == (1080, 1920), f'{v["slug"]}: {w}×{h}, se esperaba 1080×1920'
        assert 10 <= dur <= 60, f'{v["slug"]}: dura {dur:.1f} s'
        assert audio, f'{v["slug"]}: sin pista de audio'
        nombre = v.get('archivo') or (f"{int(v['n']):02d}-{v['slug']}.mp4" if v.get('n') else f"extra-{v['slug']}.mp4")
        ruta = f'social/tiktok/{nombre}'
        shutil.copy(mp4, os.path.join(ROOT, ruta))
        prev = f"social/tandas/previews/{v['slug']}.jpg"
        preview(mp4, dur, os.path.join(ROOT, prev))
        e = dict(v, texto=texto, ruta=ruta); entries.append(e)
        tags = ' '.join(re.findall(r'#\w+', texto))
        rows.append(f"### {v['fecha']} · {v['slug']}\n"
                    f"![vista previa]({RAW.format(repo=repo, ref=ref, path=prev)})\n\n"
                    f"▶️ [Ver vídeo]({RAW.format(repo=repo, ref=ref, path=ruta)}) · {dur:.0f} s · {os.path.getsize(mp4) / 1e6:.1f} MB\n\n"
                    f"> {texto.replace(tags, '').strip()}\n>\n> {tags}\n")
        print(f'  ✔ {ruta} ({dur:.1f} s)', flush=True)
    update_agenda(t, agenda_section(t, entries, pr))
    resumen = (f"<!-- tanda-preview -->\n## 🎬 {t['titulo']}: vídeos listos para revisar\n\n"
               f"Las respuestas se han comprobado con código y cada vídeo es 1080×1920 con audio.\n\n"
               + '\n'.join(rows) +
               "\n---\n**Para aprobar:** fusiona este PR. Los vídeos pasan a «APROBADO» en `social/AGENDA.md` "
               "y la tarea diaria los publica a las 19:37 de su fecha.\n\n"
               "**Para cambiar algo:** escribe un comentario aquí. Si cambia el texto o el reto, se vuelve a renderizar solo.\n")
    open(os.path.join(OUT, 'resumen.md'), 'w', encoding='utf-8').write(resumen)
    print('Listo:', len(entries), 'vídeos')


if __name__ == '__main__':
    main()
