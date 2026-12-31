"""Сайт студии OctoTechnology: одна страница на 4 языках.

    python3 tools/build.py      # index.html, uk/, ru/, sk/, 404.html, sitemap.xml, robots.txt

Тексты: content/<язык>.json. Готовые страницы руками не править. Зависимостей нет.
"""
import html
import json
import time
from pathlib import Path

SITE_URL = "https://octotechnology.dev/"            # домен студии
MARK_URL = "https://markthecat.com/"     # сайт Марка
MAJSTRO_URL = "https://majstro.octotechnology.dev/"     # словацкий в корне
PLUSIK_URL = "https://plusik.octotechnology.dev/"       # английский в корне
EMAIL = "octo.technology.dev@gmail.com"
LANGS = {"en": "EN", "uk": "УКР", "ru": "РУС", "sk": "SK"}
APPS = ["twomeows", "marks-garage", "mark-the-cat", "marks-art", "marks-home", "marks-trains"]
CHANNELS = [("yt_en", "Mark the Cat", "MarkTheCatKids"), ("yt_sk", "Kocúr Mark", "KocurMarkSK"), ("yt_cs", "Kocour Mark", "KocourMarkCZ")]
ROOT = Path(__file__).resolve().parent.parent
VER = time.strftime("%Y%m%d%H%M")                  # номер версии у style.css и live.js: иначе у посетителей останутся старые из кэша


def write(path, text):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("  wrote", path)


def url(lang):
    return SITE_URL + ("" if lang == "en" else lang + "/")


# Рисованное море. Дно первого экрана (SAND) продолжается фоном раздела Марка.
def coral(x, y, k, c, flip=1):
    return (f'<g transform="translate({x} {y}) scale({k * flip} {k})" stroke="{c}" stroke-linecap="round" fill="none">'
            '<path stroke-width="17" d="M0 0C-4-40 2-70 0-118M0-42C-8-66-42-62-44-104M0-62C10-84 40-80 42-126"/><path stroke-width="12" d="M-42-82C-58-88-66-100-66-120M42-104C58-108 66-120 64-140M0-96C-8-110-16-118-16-138"/></g>')


def weed(x, y, h, c, d=0):
    return f'<path class="weed" style="animation-delay:-{d}s" fill="{c}" d="M{x - 9} {y}C{x - 34} {y - h * .35:.0f} {x + 16} {y - h * .6:.0f} {x - 6} {y - h}C{x + 40} {y - h * .62:.0f} {x - 4} {y - h * .32:.0f} {x + 11} {y}Z"/>'


FISH = '<path d="M0 0C14-15 40-15 54 0C40 15 14 15 0 0L-17-12L-12 0L-17 12Z"/>'
SEA = f'''<svg class="rays" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMin slice" aria-hidden="true"><g fill="#a9fff2"><path opacity=".10" d="M820-20H960L560 900H260Z"/><path opacity=".08" d="M1040-20H1110L1010 900H800Z"/><path opacity=".09" d="M1200-20H1370L1590 900H1240Z"/><path opacity=".06" d="M610-20H660L190 900H40Z"/></g></svg>
      <svg class="floor" viewBox="0 0 1600 420" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
        <path fill="#0b6673" d="M0 210C120 150 190 190 300 140S520 200 660 150S900 70 1040 130S1300 90 1420 120S1540 100 1600 80V420H0Z"/>
        <g fill="#7fe3da" opacity=".75"><g class="fish"><g transform="translate(250 226) scale(.62)">{FISH}</g><g transform="translate(312 254) scale(.5)">{FISH}</g><g transform="translate(196 262) scale(.46)">{FISH}</g></g></g>
        <path fill="#084f5e" d="M0 268C90 214 170 254 270 236S440 300 600 262S820 196 960 236S1190 282 1330 214S1520 190 1600 176V420H0Z"/>
        {weed(96, 330, 190, "#0f8a7d")}{weed(134, 336, 140, "#13a08d", 2)}{weed(1492, 316, 230, "#0f8a7d", 1)}{weed(1534, 322, 170, "#13a08d", 3)}{weed(724, 352, 110, "#0f8a7d", 2)}
        {coral(210, 362, .95, "#ff7a5c")}{coral(1396, 352, 1.15, "#ff7a5c", -1)}{coral(1296, 372, .6, "#c65a8f")}{coral(300, 380, .55, "#c65a8f", -1)}{coral(1010, 372, .72, "#ff7a5c")}{coral(948, 366, .42, "#c65a8f", -1)}{weed(560, 356, 130, "#13a08d", 1)}
        <path fill="#ffb14e" d="M0 336C160 296 300 352 470 346S760 322 930 348S1250 360 1390 326S1540 312 1600 318V420H0Z"/>
        <path fill="#ffc46b" d="M0 366C200 330 330 378 520 374S820 350 990 376S1290 388 1430 356S1560 348 1600 352V421H0Z"/>
        <g fill="#ffb14e"><ellipse cx="690" cy="398" rx="26" ry="5"/><ellipse cx="1130" cy="398" rx="34" ry="5"/><ellipse cx="120" cy="388" rx="22" ry="4"/></g>
        <g transform="translate(618 384) rotate(-14)"><path fill="#ff7a5c" stroke="#e2583c" stroke-width="3" stroke-linejoin="round" d="M0-27L8-9L27-8L12 5L17 24L0 13L-17 24L-12 5L-27-8L-8-9Z"/></g>
      </svg>'''
DEEP = f'''<svg class="floor" viewBox="0 0 1600 420" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
        <path fill="#073c48" d="M0 210C160 130 330 250 520 206S860 120 1060 196S1400 236 1600 130V420H0Z"/>
        {weed(1130, 330, 180, "#0b5a5c", 1)}{weed(1500, 330, 250, "#0b5a5c")}{weed(1548, 336, 170, "#0d6a68", 2)}{weed(60, 350, 150, "#0b5a5c", 3)}
        {coral(1420, 350, .9, "#8c4a50")}{coral(1180, 372, .5, "#6b3a5c", -1)}
        <path fill="#04252e" d="M0 330C240 280 460 350 760 326S1290 300 1600 336V421H0Z"/>
      </svg>'''
WAVE = "M-40 150 H250 C310 150 322 70 380 70 S450 228 510 228 S580 48 640 48 S710 228 770 228 S840 80 900 80 S970 150 1030 150 H1640"
TAPE = "".join(f'<path class="{c}" d="{WAVE}"/>' for c in ("t-edge", "t-body", "t-tick", "t-five"))
VIDEOS = {"yt_en": ["bEHJvqeY7do", "1Apke6_GItw", "m4APx9CTZGc"], "yt_sk": ["E8UerQ-d4yY", "r7MAVkxqp_U", "zXyL-duy-zs"], "yt_cs": []}   # обложки: assets/yt/<id>.webp


# слои кота показываем вместе: иначе на медленной сети лапа появляется раньше тела
WAIT = '<script>(function(s){var c=s.parentNode,i=[].slice.call(c.querySelectorAll("img")),n=i.length,ok=function(){c.classList.remove("wait")};c.classList.add("wait");i.forEach(function(e){var d=function(){--n||ok()};if(e.complete)d();else e.onload=e.onerror=d});setTimeout(ok,8000)})(document.currentScript)</script>'


def live_mark(a):
    """Марк машет лапой и моргает. Слои делает ../mark/tools/live_cats.py (поза host), здесь их копия; движение в style.css."""
    c = json.loads((ROOT / "content/mark-live.json").read_text(encoding="utf-8"))
    return '<span class="mark-img live-cat">' + "".join(
        f'<img class="{k}" src="{a}live/mark-{k}.webp" alt="" width="{v["w"]}" height="{v["h"]}" style="{v["css"]}">' for k, v in c.items()) + WAIT + "</span>"


def page(lang):
    d = json.loads((ROOT / f"content/{lang}.json").read_text(encoding="utf-8"))
    t = {k: html.escape(v) for k, v in d.items() if isinstance(v, str)}
    r = "" if lang == "en" else "../"
    a = r + "assets/"
    m = MARK_URL + ("" if lang == "en" else lang + "/")
    alt = "".join(f'  <link rel="alternate" hreflang="{l}" href="{url(l)}">\n' for l in LANGS)
    langs = "".join(f'<a href="{r}{"" if l == "en" else l + "/"}index.html" lang="{l}"{" aria-current=page" if l == lang else ""}>{n}</a>'
                    for l, n in LANGS.items())
    apps = "".join(f'<li><a href="{m}apps/{x}/"><img src="{a}scenes/{x}.webp" alt="" width="800" height="450" loading="lazy">'
                   f'<strong>{html.escape(d["apps"][x][0])}</strong><span>{html.escape(d["apps"][x][1])}</span></a></li>' for x in APPS)
    yt = ""
    for k, name, nick in CHANNELS:
        ch = f"https://www.youtube.com/@{nick}"
        v = "".join(f'<a class="vid" href="https://www.youtube.com/watch?v={i}" target="_blank" rel="noopener" aria-label="{name}: YouTube"><img src="{a}yt/{i}.webp" alt="" width="640" height="360" loading="lazy"><i></i></a>' for i in VIDEOS[k])
        v = v or f'<div class="soon"><p>{t["yt_soon"]}</p><img src="{a}mark-point.webp" alt="" width="454" height="520" loading="lazy"></div>'
        yt += (f'<li><div class="ch"><h3>{name}</h3><p>{t[k]}</p><a class="txt" href="{ch}" target="_blank" rel="noopener">{t["yt_open"]}</a></div><div class="vids">{v}</div></li>')
    maj = f'<a class="btn" href="{MAJSTRO_URL}{"" if lang == "sk" else lang + "/"}">{t["maj_cta"]}</a>' if MAJSTRO_URL else ""
    ld = json.dumps({"@context": "https://schema.org", "@type": "Organization", "name": "OctoTechnology", "url": SITE_URL,
                     "logo": SITE_URL + "assets/android-chrome-512.png", "email": EMAIL,
                     "sameAs": [f"https://www.youtube.com/@{n}" for _, _, n in CHANNELS]}, ensure_ascii=False)
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{t["title"]}</title>
  <meta name="description" content="{t["desc"]}">
  <meta name="theme-color" content="#0c8f97">
  <link rel="canonical" href="{url(lang)}">
{alt}  <link rel="alternate" hreflang="x-default" href="{SITE_URL}">
  <meta property="og:title" content="{t["title"]}">
  <meta property="og:description" content="{t["desc"]}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{url(lang)}">
  <meta property="og:site_name" content="OctoTechnology">
  <meta property="og:image" content="{SITE_URL}assets/og-cover.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="{a}favicon.ico" sizes="48x48">
  <link rel="icon" type="image/png" sizes="32x32" href="{a}favicon-32.png">
  <link rel="apple-touch-icon" href="{a}apple-touch-icon-180.png">
  <link rel="preload" href="{a}fonts/rounded.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="{a}fonts/onest.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="{r}style.css?v={VER}">
  <script type="application/ld+json">{ld}</script>
</head>
<body>
  <div class="sea" id="top">
      {SEA}
    <header class="bar">
      <a class="logo" href="#top"><img src="{a}octo.webp" alt="" width="34" height="42">OctoTechnology</a>
      <nav aria-label="{t["nav"]}"><a href="#projects">{t["nav_projects"]}</a><a href="#youtube">YouTube</a><a href="#about">{t["nav_about"]}</a><a href="#contact">{t["nav_contact"]}</a></nav>
      <div class="langs">{langs}</div>
    </header>
    <div class="hero">
      <div class="hero-text">
        <h1>{t["h1"]}</h1>
        <p>{t["lead"]}</p>
        <a class="btn" href="#projects">{t["cta_projects"]}</a>
      </div>
      <div class="octo">
        <span class="live" data-video="{a}video/octo"><img src="{a}octo-still.webp" alt="{t["octo_alt"]}" width="720" height="752" fetchpriority="high"></span>
        <a class="bub b1" href="#projects"><img src="{a}mark-head.webp" alt="{t["mark_name"]}" width="400" height="300"></a>
        <a class="bub b2" href="#plusik"><img src="{a}plusik-face.webp" alt="Plusik" width="360" height="360"></a>
        <a class="bub b3" href="#majstro"><img src="{a}majstro.webp" alt="Majstro" width="640" height="450"></a>
        <a class="bub b4" href="#youtube" aria-label="YouTube"><i class="play"></i></a>
        <s class="d1"></s><s class="d2"></s><s class="d3"></s><s class="d4"></s><s class="d5"></s>
      </div>
    </div>
  </div>

  <main>
    <section id="projects" class="mark">
      <div class="wrap">
        <div class="mark-head"><h2>{t["mark_name"]}</h2><p>{t["mark_text"]}</p><a class="btn" href="{m}">{t["mark_cta"]}</a></div>
        {live_mark(a)}
        <ul class="apps">{apps}</ul>
      </div>
    </section>

    <section id="plusik" class="plusik">
      <div class="wrap">
        <div class="phones"><img src="{a}plusik-2.webp" alt="" width="600" height="1304" loading="lazy"><img src="{a}plusik-1.webp" alt="" width="600" height="1304" loading="lazy"></div>
        <div class="txts"><img class="face" src="{a}plusik-face.webp" alt="" width="360" height="360" loading="lazy">
          <h2>{t["plusik_h"]}</h2><p>{t["plusik_text"]}</p><p class="note">{t["plusik_note"]}</p>
          <div class="row"><a class="btn" href="{PLUSIK_URL}{"" if lang == "en" else lang + "/"}">{t["plusik_cta"]}</a><a class="txt" href="{PLUSIK_URL}privacy.html">{t["privacy"]}</a><a class="txt" href="{PLUSIK_URL}{"" if lang == "en" else lang + "/"}support.html">{t["support"]}</a></div></div>
      </div>
    </section>

    <section id="majstro" class="majstro">
      <svg class="tape" viewBox="0 0 1600 280" aria-hidden="true">{TAPE}</svg>
      <div class="wrap">
        <div class="txts"><img class="tool" src="{a}majstro.webp" alt="" width="640" height="450" loading="lazy"><h2>{t["maj_h"]}</h2><p>{t["maj_text"]}</p><p class="note">{t["maj_note"]}</p>{maj}</div>
        <div class="phone"><img src="{a}majstro-{lang}.webp" alt="" width="560" height="1216" loading="lazy"></div>
      </div>
    </section>

    <section id="youtube" class="yt"><div class="wrap"><h2>{t["yt_title"]}</h2><p class="sub">{t["yt_text"]}</p><ul>{yt}</ul></div></section>

    <section id="about" class="about"><div class="wrap">
      <span class="intro" data-video="{a}video/logo" data-pause="7"><img src="{a}logo-still.webp" alt="OctoTechnology" width="800" height="467"></span>
      <div><h2>{t["about_title"]}</h2><p>{t["about_1"]}</p><p>{t["about_2"]}</p></div>
    </div></section>
  </main>

  <footer id="contact" class="deep">
    {DEEP}
    <div class="wrap">
      <span class="bye" data-video="{a}video/octo"><img src="{a}octo-still.webp" alt="" width="720" height="752" loading="lazy"></span>
      <h2>{t["contact_title"]}</h2><p>{t["contact_text"]}</p>
      <a class="mail" href="mailto:{EMAIL}">{EMAIL}</a>
      <div class="foot"><span>© 2026 OctoTechnology</span><a href="{m}">{t["mark_name"]}</a><a href="{MARK_URL}privacy/">{t["policies"]}</a></div>
    </div>
  </footer>
  <script src="{r}live.js?v={VER}"></script>
</body>
</html>
'''


def main():
    for l in LANGS:
        write(("" if l == "en" else l + "/") + "index.html", page(l))
    write("404.html", '<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
          '<title>Page not found — OctoTechnology</title><link rel="icon" href="/assets/favicon.ico" sizes="48x48"><link rel="stylesheet" href="/style.css"></head><body class="lost"><img src="/assets/octo.webp" alt="" width="160" height="195">'
          '<h1>This page isn’t here</h1><a class="btn" href="/">OctoTechnology home</a></body></html>\n')
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{url(l)}</loc></url>\n" for l in LANGS) + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}sitemap.xml\n")


if __name__ == "__main__":
    main()
