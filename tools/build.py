"""Сайт студии OctoTechnology: одна страница на 4 языках.

    python3 tools/build.py      # index.html, uk/, ru/, sk/, 404.html, sitemap.xml, robots.txt

Тексты: content/<язык>.json. Готовые страницы руками не править. Зависимостей нет.
"""
import html
import json
import re
from pathlib import Path

SITE_URL = "https://octotechnology.dev/"            # домен студии
MARK_URL = "https://octotechnology1.github.io/"     # сайт Марка; после подключения домена -> https://markthecat.com/
MAJSTRO_URL = ""     # сайт Majstro (словацкий в корне), например "https://getmajstro.com/"; пока пусто, кнопки на карточке нет
EMAIL = "octo.technology.dev@gmail.com"
LANGS = {"en": "EN", "uk": "УКР", "ru": "РУС", "sk": "SK"}
APPS = ["twomeows", "marks-garage", "mark-the-cat", "marks-art", "marks-home", "marks-trains"]
CHANNELS = [("yt_en", "Mark the Cat", "MarkTheCatKids"), ("yt_sk", "Kocúr Mark", "KocurMarkSK"), ("yt_cs", "Kocour Mark", "KocourMarkCZ")]
ROOT = Path(__file__).resolve().parent.parent


def write(path, text):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("  wrote", path)


def url(lang):
    return SITE_URL + ("" if lang == "en" else lang + "/")


def page(lang):
    d = json.loads((ROOT / f"content/{lang}.json").read_text(encoding="utf-8"))
    t = {k: html.escape(v) for k, v in d.items() if isinstance(v, str)}
    for k in ("h1", "yt_title"):   # «YouTube-каналы» не рвётся по дефису
        t[k] = re.sub(r"(YouTube-\w+)", r'<span class="nb">\1</span>', t[k])
    r = "" if lang == "en" else "../"
    m = MARK_URL + ("" if lang == "en" else lang + "/")
    alt = "".join(f'  <link rel="alternate" hreflang="{l}" href="{url(l)}">\n' for l in LANGS)
    langs = "".join(f'<a href="{r}{"" if l == "en" else l + "/"}index.html" lang="{l}"{" aria-current=page" if l == lang else ""}>{n}</a>'
                    for l, n in LANGS.items())
    apps = "".join(f'<li><a href="{m}apps/{a}/"><img src="{r}assets/apps/{a}.webp" alt="" width="72" height="72" loading="lazy">'
                   f'<span>{html.escape(d["apps"][a])}</span></a></li>' for a in APPS)
    yt = "".join(f'<li><a href="https://www.youtube.com/@{nick}" target="_blank" rel="noopener"><span class="yt-lang">{t[k]}</span>'
                 f'<strong>{name}</strong><span class="yt-nick">@{nick}</span><i aria-hidden="true"></i></a></li>' for k, name, nick in CHANNELS)
    maj = f'<a class="btn" href="{MAJSTRO_URL}{"" if lang == "sk" else lang + "/"}">{t["maj_cta"]}</a>' if MAJSTRO_URL else ""
    ld = json.dumps({"@context": "https://schema.org", "@type": "Organization", "name": "OctoTechnology", "url": SITE_URL,
                     "logo": SITE_URL + "assets/android-chrome-512.png", "email": EMAIL}, ensure_ascii=False)
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{t["title"]}</title>
  <meta name="description" content="{t["desc"]}">
  <meta name="theme-color" content="#07343c">
  <link rel="canonical" href="{url(lang)}">
{alt}  <link rel="alternate" hreflang="x-default" href="{SITE_URL}">
  <meta property="og:title" content="{t["title"]}">
  <meta property="og:description" content="{t["desc"]}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{url(lang)}">
  <meta property="og:site_name" content="OctoTechnology">
  <meta property="og:image" content="{SITE_URL}assets/og-cover.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="{r}assets/favicon.ico" sizes="48x48">
  <link rel="icon" type="image/png" sizes="32x32" href="{r}assets/favicon-32.png">
  <link rel="apple-touch-icon" href="{r}assets/apple-touch-icon-180.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Nunito:wght@500;700;900&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{r}style.css">
  <script type="application/ld+json">{ld}</script>
</head>
<body>
  <div class="top">
    <header class="bar">
      <a class="logo" href="#top"><img src="{r}assets/octo.webp" alt="" width="34" height="42">OctoTechnology</a>
      <nav aria-label="{t["nav"]}"><a href="#projects">{t["nav_projects"]}</a><a href="#youtube">YouTube</a><a href="#about">{t["nav_about"]}</a><a href="#contact">{t["nav_contact"]}</a></nav>
      <div class="langs">{langs}</div>
    </header>
    <section class="hero" id="top">
      <div>
        <h1>{t["h1"]}</h1>
        <p>{t["lead"]}</p>
        <div class="row"><a class="btn" href="#projects">{t["cta_projects"]}</a><a class="btn line" href="#youtube">{t["cta_youtube"]}</a></div>
      </div>
      <picture><source srcset="{r}assets/octo.webp" media="(prefers-reduced-motion: reduce)"><img src="{r}assets/octo-hero.webp" alt="{t["octo_alt"]}" width="440" height="458"></picture>
    </section>
  </div>

  <main>
    <section id="projects" class="wrap">
      <h2>{t["projects"]}</h2>

      <article class="project mark">
        <div class="project-text">
          <p class="for">{t["mark_for"]}</p>
          <h3>{t["mark_name"]}</h3>
          <p>{t["mark_text"]}</p>
          <a class="btn" href="{m}">{t["mark_cta"]}</a>
        </div>
        <img class="hero-img" src="{r}assets/mark.webp" alt="{t["mark_name"]}" width="400" height="520" loading="lazy">
        <ul class="apps">{apps}</ul>
      </article>

      <article class="project plusik">
        <div class="project-text">
          <p class="for">{t["plusik_for"]}</p>
          <h3>Plusik</h3>
          <p>{t["plusik_text"]}</p>
          <p class="note">{t["plusik_note"]}</p>
          <div class="row"><a class="btn" href="{m}apps/plusik/">{t["plusik_cta"]}</a>
          <a class="txt" href="{MARK_URL}apps/plusik/privacy-ios.html">{t["privacy"]}</a><a class="txt" href="{MARK_URL}apps/plusik/support.html">{t["support"]}</a></div>
        </div>
        <img class="icon-img" src="{r}assets/apps/plusik.webp" alt="Plusik" width="256" height="256" loading="lazy">
      </article>

      <article class="project majstro">
        <div class="project-text">
          <p class="for">{t["maj_for"]}</p>
          <h3>Majstro</h3>
          <p>{t["maj_text"]}</p>
          <p class="note">{t["maj_note"]}</p>
          {maj}
        </div>
        <img class="maj-img" src="{r}assets/majstro.webp" alt="Majstro" width="640" height="450" loading="lazy">
      </article>
    </section>

    <section id="youtube" class="wrap">
      <h2>{t["yt_title"]}</h2>
      <p class="sub">{t["yt_text"]}</p>
      <ul class="channels">{yt}</ul>
    </section>

    <section id="about" class="about">
      <div class="wrap">
        <div><h2>{t["about_title"]}</h2><img class="intro" src="{r}assets/logo-still.webp" data-anim="{r}assets/logo-anim.webp" alt="OctoTechnology" width="800" height="467"></div>
        <div><p>{t["about_1"]}</p><p>{t["about_2"]}</p></div>
      </div>
    </section>

    <section id="contact" class="wrap contact">
      <h2>{t["contact_title"]}</h2>
      <p class="sub">{t["contact_text"]}</p>
      <a class="mail" href="mailto:{EMAIL}">{EMAIL}</a>
    </section>
  </main>

  <footer><div class="wrap"><span>© 2026 OctoTechnology</span><a href="{MARK_URL}privacy/">{t["policies"]}</a></div></footer>
  <script>
    // логотип: осьминог заплывает один раз, когда раздел «О студии» виден
    (function () {{
      var i = document.querySelector(".intro");
      if (!("IntersectionObserver" in window) || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
      new IntersectionObserver(function (e, o) {{ if (e[0].isIntersecting) {{ o.disconnect(); i.src = i.dataset.anim; }} }}, {{ threshold: .6 }}).observe(i);
    }})();
  </script>
</body>
</html>
'''


def main():
    for l in LANGS:
        write(("" if l == "en" else l + "/") + "index.html", page(l))
    write("404.html", '<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
          '<title>Page not found — OctoTechnology</title><link rel="stylesheet" href="/style.css"></head><body class="lost"><img src="/assets/octo.webp" alt="" width="160" height="195">'
          '<h1>This page isn’t here</h1><a class="btn" href="/">OctoTechnology home</a></body></html>\n')
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{url(l)}</loc></url>\n" for l in LANGS) + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}sitemap.xml\n")


if __name__ == "__main__":
    main()
