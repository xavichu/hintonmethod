#!/usr/bin/env python3
"""Genera la web de promoción de Hinton Method (GitHub Pages), en inglés con versión española en /es/.

Uso: python3 build.py  →  escribe el sitio en ./docs
Editar CONFIG para el proveedor (pt) de App Store Connect, el dominio y GoatCounter.
Los textos están en content.py (EN y ES, mismas claves); los estilos, en style.css.
"""
import html, json, shutil, datetime, zipfile
from pathlib import Path
from content import UI, HOME, ARTICLES, PAGES

ROOT = Path(__file__).parent
OUT = ROOT / "docs"  # GitHub Pages publica desde /docs

CONFIG = {
    "base": "https://xavichu.github.io/hintonmethod/",
    "app_id": "6826520635",
    "pt": "129671301",            # proveedor de App Store Connect (provider.providerId); vacío = enlace sin campaña
    "goatcounter": "",   # p. ej. "hintonmethod" → https://hintonmethod.goatcounter.com
    "support": "appsupportxav@gmail.com",
    "app_privacy": "https://hinton-method.vercel.app/privacy.html",
    "web_version": {"en": "https://hinton-method.vercel.app", "es": "https://hinton-method.vercel.app/es"},
}
TODAY = datetime.date(2026, 12, 3).isoformat()
LANGS = ("en", "es")
PREFIX = {"en": "", "es": "es/"}


def store(lang, ct):
    """Enlace al App Store del idioma, con campaña (ct) si hay proveedor. En ES se añade el sufijo -es al ct."""
    country = "es/" if lang == "es" else ""
    ct = ct + ("-es" if lang == "es" else "")
    if CONFIG["pt"]:
        return f"https://apps.apple.com/{country}app/apple-store/id{CONFIG['app_id']}?pt={CONFIG['pt']}&ct={ct}&mt=8"
    return f"https://apps.apple.com/{country}app/id{CONFIG['app_id']}"


def esc(s):
    return html.escape(s, quote=True)


CSS = (ROOT / "style.css").read_text(encoding="utf-8")

APPLE_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16.4 12.6c0-2.4 2-3.6 2.1-3.6-1.1-1.7-2.9-1.9-3.5-1.9-1.5-.2-2.9.9-3.7.9-.8 0-1.9-.9-3.2-.8-1.6 0-3.2 1-4 2.5-1.7 3-.4 7.4 1.2 9.8.8 1.2 1.8 2.5 3 2.4 1.2 0 1.7-.8 3.1-.8s1.9.8 3.2.8c1.3 0 2.1-1.2 2.9-2.4.9-1.4 1.3-2.7 1.3-2.8 0 0-2.4-.9-2.4-3.9zM14.1 5.4c.7-.8 1.1-1.9 1-3-1 0-2.1.7-2.8 1.5-.6.7-1.2 1.8-1 2.9 1 .1 2.1-.6 2.8-1.4z"/></svg>'


def btn(lang, ct, label=None):
    label = label or UI[lang]["download"]
    return f'<a class="btn" href="{esc(store(lang, ct))}">{APPLE_SVG}{label}</a>'


def fill(text, lang, up, root_up):
    """Sustituye marcadores de content.py: {up} raíz del idioma, {asset} carpeta assets, {shot} sufijo de capturas."""
    u = UI[lang]
    reps = {
        "{up}": up, "{asset}": root_up + "assets/",
        "{shot}": "-es" if lang == "es" else "", "{price}": u["price"],
        "{web}": CONFIG["web_version"][lang], "{support}": CONFIG["support"],
        "{app_privacy}": CONFIG["app_privacy"], "{app_id}": CONFIG["app_id"], "{today}": TODAY,
    }
    for k, v in reps.items():
        text = text.replace(k, v)
    while "{btn:" in text:  # {btn:ct} o {btn:ct|Etiqueta}
        i = text.index("{btn:"); j = text.index("}", i)
        ct, _, label = text[i + 5:j].partition("|")
        text = text[:i] + btn(lang, ct, label or None) + text[j + 1:]
    while "{store:" in text:
        i = text.index("{store:"); j = text.index("}", i)
        text = text[:i] + esc(store(lang, text[i + 7:j])) + text[j + 1:]
    return text


def url_of(lang, path):
    p = PREFIX[lang] + path
    return CONFIG["base"] + p.replace("index.html", "")


def page(lang, path, title, desc, body, alt_path, extra_head=""):
    """path y alt_path son relativos a la raíz de cada idioma (sin es/)."""
    u = UI[lang]
    full = PREFIX[lang] + path
    up = "../" * path.count("/")
    root_up = "../" * full.count("/")
    other = "es" if lang == "en" else "en"
    other_href = root_up + PREFIX[other] + alt_path
    en_path, es_path = (path, alt_path) if lang == "en" else (alt_path, path)
    alts = (f'<link rel="alternate" hreflang="en" href="{esc(url_of("en", en_path))}">'
            f'<link rel="alternate" hreflang="es" href="{esc(url_of("es", es_path))}">'
            f'<link rel="alternate" hreflang="x-default" href="{esc(url_of("en", en_path))}">')
    gc = ""
    if CONFIG["goatcounter"]:
        gc = f'<script data-goatcounter="https://{CONFIG["goatcounter"]}.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>'
    a = root_up + "assets/"
    body = fill(body, lang, up, root_up)
    doc = f"""<!doctype html>
<html lang="{lang}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{esc(url_of(lang, path))}">{alts}
<meta name="msvalidate.01" content="9B3D9525C2AD9A3EFCC7F4434F40CC27">
<meta name="apple-itunes-app" content="app-id={CONFIG['app_id']}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Hinton Method">
<meta property="og:locale" content="{'es_ES' if lang == 'es' else 'en_US'}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{esc(url_of(lang, path))}"><meta property="og:image" content="{esc(CONFIG['base'] + 'assets/og' + ('-es' if lang == 'es' else '') + '.png')}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f5ead8">
<link rel="icon" href="{a}favicon.png"><link rel="apple-touch-icon" href="{a}apple-touch-icon.png">
<style>{CSS}</style>{extra_head}{gc}
</head><body>
<div class="wrap"><header class="top">
<a class="brand" href="{up}index.html"><img src="{a}icon-1024.png" alt="">Hinton Method</a>
<nav><a href="{up}index.html#how" class="hide-s">{u['nav_how']}</a><a href="{up}learn/index.html">{u['nav_learn']}</a><a href="{esc(store(lang, 'web-nav'))}" class="hide-s">{u['nav_app']}</a><a class="lang" href="{other_href}" hreflang="{other}" lang="{other}" title="{u['switch_title']}">{u['switch']}</a></nav>
</header></div>
{body}
<div class="wrap"><footer>
<p><a href="{up}learn/index.html">{u['nav_learn']}</a><a href="{up}support.html">{u['support']}</a><a href="{up}privacy.html">{u['privacy']}</a><a href="{up}press.html">{u['press']}</a><a href="{CONFIG['web_version'][lang]}">{u['browser']}</a><a href="{other_href}" lang="{other}">{u['switch_long']}</a></p>
<p>{u['footer']}</p>
</footer></div>
</body></html>"""
    f = OUT / full
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(doc, encoding="utf-8")


if OUT.exists():
    shutil.rmtree(OUT)

for lang in LANGS:
    other = "es" if lang == "en" else "en"
    u = UI[lang]
    cards = ""
    for art in ARTICLES:
        a, b = art[lang], art[other]
        body = (f"<article>{a['body']}<div class=\"appbox\"><img src=\"{{asset}}icon-1024.png\" alt=\"\">"
                f"<div><p>{u['appbox']}</p>{{btn:learn-{art['id']}|{u['get']}}}</div></div></article>")
        ld = {"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["desc"],
              "inLanguage": lang, "datePublished": TODAY, "author": {"@type": "Person", "name": "Javier Gonzalez"}}
        page(lang, f"learn/{a['slug']}.html", f"{a['title']} · Hinton Method", a["desc"], body,
             f"learn/{b['slug']}.html", extra_head=f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>')
        cards += f'<a class="card" href="{{up}}learn/{a["slug"]}.html"><h3>{esc(a["title"])}</h3><p class="small">{esc(a["desc"])}</p></a>'
    L = u["learn_index"]
    page(lang, "learn/index.html", L["title"], L["desc"],
         f'<div class="wrap"><section class="learn" style="border:0;padding-top:20px"><p class="kicker">{u["nav_learn"]}</p><h1>{L["h1"]}</h1><p class="lede">{L["lede"]}</p><div class="grid3">{cards}</div></section></div>',
         "learn/index.html")
    H = HOME[lang]
    faq = "".join(f"<details><summary>{esc(q)}</summary><p>{a}</p></details>" for q, a in H["faq"])
    ld_app = {"@context": "https://schema.org", "@type": "MobileApplication", "name": "Hinton Method", "inLanguage": lang,
              "operatingSystem": "iOS 15+", "applicationCategory": "GameApplication",
              "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR" if lang == "es" else "USD"},
              "downloadUrl": f"https://apps.apple.com/app/id{CONFIG['app_id']}"}
    page(lang, "index.html", H["title"], H["desc"], H["body"].replace("{cards}", cards).replace("{faq}", faq), "index.html",
         extra_head=f'<script type="application/ld+json">{json.dumps(ld_app, ensure_ascii=False)}</script>')
    for key, P in PAGES.items():
        gc_line = P[lang]["gc_on"] if CONFIG["goatcounter"] else P[lang]["gc_off"]
        page(lang, f"{key}.html", P[lang]["title"], P[lang]["desc"], P[lang]["body"].replace("{gc_line}", gc_line), f"{key}.html")

shutil.copytree(ROOT / "assets", OUT / "assets", dirs_exist_ok=True)
with zipfile.ZipFile(OUT / "assets/hinton-method-press-kit.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted((ROOT / "assets").glob("*")):
        if f.name.startswith(("icon-1024", "shot-", "og")):
            z.write(f, f.name)

# verificación de buscadores (no van al sitemap)
VERIFY = {"google4e8c6391d0ae7235.html": "google-site-verification: google4e8c6391d0ae7235.html"}
INDEXNOW_KEY = "c9422ff95ab21b9dba9572f1238b490d"   # clave pública de IndexNow (fichero en la web)
(OUT / f"{INDEXNOW_KEY}.txt").write_text(INDEXNOW_KEY)
for name, body in VERIFY.items():
    (OUT / name).write_text(body, encoding="utf-8")

pages = sorted(p.relative_to(OUT).as_posix() for p in OUT.rglob("*.html") if p.name not in VERIFY)
urls = "".join(f"<url><loc>{CONFIG['base']}{p.replace('index.html', '')}</loc><lastmod>{TODAY}</lastmod></url>" for p in pages)
(OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {CONFIG['base']}sitemap.xml\n")
(OUT / ".nojekyll").write_text("")
print(f"{len(pages)} páginas en {OUT}")
