#!/usr/bin/env python3
"""Build the static trilingual site from content/{kk,ru,en}.json.

Usage:
    python3 tools/build.py                                   # pages, index, 404, robots.txt
    python3 tools/build.py --base-url https://<live-url>     # + sitemap.xml (needs the public URL)

Writes site/index.html (start menu), site/404.html (GAME OVER) and the same six
pages in site/kk/, site/ru/, site/en/. All text comes from the JSON files; this
script only holds the page structure, so every language gets identical HTML.
Edit the JSON (or this file), then rebuild. Do not edit the generated HTML by hand.
Standard library only.
"""
import hashlib
import json
import re
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
LANGS = ["kk", "ru", "en"]          # order used in switchers and menus
PAGES = ["index", "education", "portfolio", "life", "plans", "contact"]
EMAIL = "asanbahit@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/bakhyt-assan/"
GITHUB = "https://github.com/Assan-Bakhyt"
TELEGRAM = "https://t.me/Sandew"      # public username, published at the student's request (2026-12-06)
CSS = ["fonts", "tokens", "base", "layout", "components"]
# JS feature modules per page (progressive enhancement, all loaded with defer)
JS = {
    "index": ["feature-menu", "feature-resume", "feature-timeline", "feature-toasts"],
    "contact": ["feature-menu", "feature-contact-form", "feature-toasts"],
}


def e(text):
    """Escape text for HTML (also quotes, so it is safe inside attributes)."""
    return escape(str(text), quote=True)


# Technologies the student really used (see the "stack" lines in content/*.json).
# Icons: Simple Icons (CC0, vector, LICENSES.md). Shown faintly behind the page and
# always gently moving; decorative only.
TECH = ["python", "django", "fastapi", "react", "streamlit", "pandas",
        "numpy", "sqlite", "html5", "jinja", "git", "github"]

# Loaded in <head> WITHOUT defer on purpose: it sets data-theme before the page is
# painted, so a visitor who chose the light theme never sees a dark flash (FR-15).
THEME_JS = "feature-theme"
HEAD_JS = [THEME_JS]


def tech_sky():
    icons = "".join(f'<span class="tech-sky__icon tech--{t}"></span>' for t in TECH)
    return f'<div class="tech-sky" aria-hidden="true">{icons}</div>'


def theme_button(c, prefix="../"):
    """Light/dark switch. Hidden without JS (the page then stays in the dark theme)."""
    t = c["ui"]["theme"]
    return (f'<button class="theme-toggle" type="button" data-theme-toggle hidden '
            f'data-to-light="{e(t["toLight"])}" data-to-dark="{e(t["toDark"])}" aria-label="{e(t["toLight"])}">'
            f'<img class="sprite theme-toggle__sun" src="{prefix}assets/sprites/sun.svg" alt="" width="22" height="22">'
            f'<img class="sprite theme-toggle__moon" src="{prefix}assets/sprites/moon.svg" alt="" width="22" height="22">'
            f'</button>')


def sprite(name, scale, alt="", cls=""):
    """<img> for an SVG sprite, sized to a whole multiple of its pixel grid."""
    svg = (SITE / "assets" / "sprites" / f"{name}.svg").read_text(encoding="utf-8")
    view = svg.split('viewBox="')[1].split('"')[0].split()
    # sprite2svg.py smooths sprites to a 4x finer grid and writes data-up="4": divide it out
    # so `scale` still means "CSS pixels per original sprite pixel".
    up = int(svg.split('data-up="')[1].split('"')[0]) if 'data-up="' in svg else 1
    w, h = int(view[2]) * scale // up, int(view[3]) * scale // up
    hidden = ' aria-hidden="true"' if not alt else ""
    classes = f"sprite {cls}".strip()
    return (f'<img class="{classes}" src="../assets/sprites/{name}.svg" alt="{e(alt)}" '
            f'width="{w}" height="{h}"{hidden}>')


def head(c, page, title, description, prefix="../"):
    alternates = "\n".join(
        f'<link rel="alternate" hreflang="{l}" href="{prefix}{l}/{page}.html">' for l in LANGS)
    css = "\n".join(f'<link rel="stylesheet" href="{prefix}assets/css/{n}.css">' for n in CSS)
    js = "".join(f'<script src="{prefix}assets/js/{n}.js"></script>\n' for n in HEAD_JS) + "\n".join(
        f'<script src="{prefix}assets/js/{n}.js" defer></script>' for n in JS.get(page, ["feature-menu", "feature-toasts"]))
    return f"""<!DOCTYPE html>
<html lang="{c['lang']}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
{alternates}
<link rel="icon" href="{prefix}assets/sprites/star.svg" type="image/svg+xml">
{css}
{js}
</head>"""


def header(c, page):
    ui = c["ui"]
    items = []
    for p in PAGES:
        game, plain = ui["nav"][p]
        current = ' aria-current="page"' if p == page else ""
        items.append(f'<li><a href="{p}.html"{current}><span class="nav__game">{e(game)}</span>'
                     f'<span class="nav__plain">{e(plain)}</span></a></li>')
    langs = []
    for l in LANGS:
        other = CONTENT[l]
        current = ' aria-current="true"' if l == c["lang"] else ""
        langs.append(f'<li><a href="../{l}/{page}.html" hreflang="{l}" lang="{l}"{current}>'
                     f'<span aria-hidden="true">{e(other["short"])}</span>'
                     f'<span class="sr-only">{e(other["name"])}</span></a></li>')
    nl = "\n      "
    m = ui["menu"]
    # FR-17: with JS the sections, languages and theme live in a side drawer ("pause menu")
    # opened by one MENU button; without JS the same HTML is shown in the header as before.
    return f"""<body class="page-{page}">
<a class="skip-link" href="#main">{e(ui['skip'])}</a>
{tech_sky()}
<header class="hud">
  <div class="hud__bar">
    <a class="hud__home" href="index.html">{sprite('avatar', 2)}<span>{e(c['index']['h1'])}</span></a>
    <button class="menu-btn" type="button" data-menu-open aria-expanded="false" aria-controls="menu" hidden>
      <span class="menu-btn__icon" aria-hidden="true"></span><span>{e(m['open'])}</span></button>
  </div>
  <div class="drawer" id="menu" data-menu>
    <div class="drawer__head">
      <p class="drawer__title" id="menu-title">{e(m['title'])}</p>
      <button class="drawer__close" type="button" data-menu-close aria-label="{e(m['close'])}" hidden>&#x2715;</button>
    </div>
    <nav class="hud__nav" aria-label="{e(ui['navLabel'])}">
      <ol>
      {nl.join(items)}
      </ol>
    </nav>
    <div class="hud__tools">
      <p class="drawer__label">{e(ui['langLabel'])}</p>
      <ul class="lang-switch" aria-label="{e(ui['langLabel'])}">
      {nl.join(langs)}
      </ul>
      <p class="drawer__label drawer__label--theme" hidden>{e(m['theme'])}</p>
      {theme_button(c)}
    </div>
  </div>
  <div class="drawer-backdrop" data-menu-backdrop hidden></div>
</header>"""


def footer(c):
    ui = c["ui"]
    return f"""<footer class="footer">
  <div class="footer__inner">
    <p>{e(ui['footerCopy'])}</p>
    <p>{e(ui['footerBuilt'])}</p>
    <p><a href="contact.html#privacy">{e(ui['footerPrivacy'])}</a></p>
  </div>
</footer>
<div class="toast-region" data-toast-region data-prefix="{e(ui['toastPrefix'])}" aria-live="polite"></div>
</body>
</html>
"""


# ---------------------------------------------------------------- page bodies

def body_index(c):
    p = c["index"]
    d = p["dialog"]
    t = p["timeline"]
    photo = SITE / "assets" / "img" / "photo.jpg"
    if photo.exists():  # real photo (tools/photo_prep.py) in a pixel frame drawn by CSS
        portrait = (f'<span class="portrait-frame"><img class="portrait portrait--photo" '
                    f'src="../assets/img/photo.jpg" alt="{e(p["h1"])}" width="192" height="192"></span>')
    else:
        portrait = sprite("avatar", 8, alt=p["avatarAlt"], cls="portrait")
    rows = "\n      ".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in d["rows"])
    return f"""<main id="main" class="screen screen--title">
  <section class="title-screen" aria-labelledby="page-title">
    <div class="title-screen__art">
      {portrait}
      <a class="resume" href="portfolio.html" data-resume-open data-open-label="{e(p['resumeOpen'])}">
        {sprite('resume', 5, cls='resume__sprite')}
        <span class="resume__caption">{e(p['resumeCaption'])}</span>
      </a>
    </div>
    <h1 id="page-title" class="title-screen__name">{e(p['h1'])}</h1>
    <p class="title-screen__role">{e(p['role'])}</p>
    <p class="title-screen__intro">{e(p['intro'])}</p>
    <p class="title-screen__actions"><a class="btn btn--start" href="education.html"><span class="btn__cursor" aria-hidden="true">▶</span> {e(p['start'])}</a>
      <a class="btn btn--ghost" href="portfolio.html">{e(p['projects'])}</a></p>
  </section>

  <dialog class="dialog" id="resume-dialog" aria-labelledby="resume-title">
    <div class="dialog__inner">
      <div class="dialog__head">
        <h2 id="resume-title">{e(d['title'])}</h2>
        <button class="btn btn--small" type="button" data-resume-close>{e(d['close'])}</button>
      </div>
      <dl class="cv">
      {rows}
      </dl>
      <p class="dialog__links"><a href="portfolio.html">{e(d['more'])}</a> <a href="contact.html">{e(d['contact'])}</a></p>
    </div>
  </dialog>

  <section class="panel timeline" aria-labelledby="timeline-title" data-achievement="{e(t['title'])}" data-timeline>
    <h2 id="timeline-title">{e(t['title'])}</h2>
    <p>{e(t['text'])}</p>
    <div class="timeline__viewport">
      <button class="timeline__arrow" type="button" data-timeline-prev aria-label="{e(t['prev'])}" hidden>&lt;</button>
      <ol class="timeline__track" data-timeline-track tabindex="0" aria-labelledby="timeline-title">
        {timeline_items(t)}
      </ol>
      <button class="timeline__arrow" type="button" data-timeline-next aria-label="{e(t['next'])}" hidden>&gt;</button>
    </div>
  </section>
</main>"""


def timeline_items(t):
    """One <li> per event: date, category, gem marker on the dotted line, label."""
    out = []
    for ev in t["events"]:
        future = ev.get("future")
        gem = "gem-future" if future else "gem"
        note = f' <span class="sr-only">({e(t["planned"])})</span>' if future else ""
        cls = "timeline__event timeline__event--future" if future else "timeline__event"
        out.append(f'<li class="{cls}">'
                   f'<p class="timeline__date">{e(ev["date"])}</p>'
                   f'<p class="timeline__tag">{e(ev["tag"])}</p>'
                   f'{sprite(gem, 3, cls="timeline__gem")}'
                   f'<p class="timeline__label">{e(ev["label"])}{note}</p></li>')
    return NL8.join(out)


NL8 = chr(10) + " " * 8   # newline + indent inside the <ol>


def body_education(c):
    p = c["education"]
    items = []
    for i, lv in enumerate(p["levels"], 1):
        if lv.get("logo"):   # the university's own logo on a white tile (LICENSES.md), name is in the h2
            icon = (f'<img class="sprite level__sprite level__logo" src="../assets/icons/{lv["logo"]}.svg" '
                    f'alt="" width="80" height="60" aria-hidden="true">')
        else:
            icon = sprite(lv['sprite'], 5, cls='level__sprite')
        items.append(f"""<li class="level level--{lv['kind']}" data-achievement="{e(lv['name'])}">
      {icon}
      <div class="level__body">
        <p class="level__num">{e(p['levelWord'])} {i:02d}</p>
        <h2 class="level__name">{e(lv['name'])}</h2>
        <p class="level__meta">{e(lv['meta'])}</p>
        <p class="badge badge--{lv['kind']}">{e(lv['status'])}</p>
      </div>
    </li>""")
    return f"""<main id="main" class="screen">
  <h1 id="page-title">{e(p['h1'])}</h1>
  <p class="lead">{e(p['lead'])}</p>
  <ol class="levels">
    {chr(10).join('    ' + x for x in items).strip()}
  </ol>
  <p class="screen__next"><a class="btn" href="plans.html"><span class="btn__cursor" aria-hidden="true">▶</span> {e(p['next'])}</a></p>
</main>"""


def dl(pairs):
    """<dl> rows; a value that is a list becomes a row of tags (used for the stack)."""
    def value(v):
        if isinstance(v, list):
            return '<ul class="tags">' + "".join(f"<li>{e(t)}</li>" for t in v) + "</ul>"
        return e(v)
    return "".join(f"<div><dt>{e(k)}</dt><dd>{value(v)}</dd></div>" for k, v in pairs if v)


def body_portfolio(c):
    p = c["portfolio"]
    subjects = "\n      ".join(
        f'<li class="slot">{sprite("book", 4, cls="slot__sprite")}<p class="slot__code">{e(code)}</p>'
        f'<h3 class="slot__name">{e(name)}</h3>'
        f'<dl class="meta">{dl([(p["areaLabel"], area), (p["semesterLabel"], sem)])}</dl></li>'
        for code, name, area, sem in p["subjects"])
    progress = "\n      ".join(
        f'<li class="slot slot--active">{sprite("star", 4, cls="slot__sprite")}<p class="slot__code">{e(code)}</p>'
        f'<h3 class="slot__name">{e(name)}</h3><p class="slot__note">{e(note)}</p></li>'
        for code, name, note in p["progress"])
    lb = p["labels"]
    projects = "\n      ".join(
        f'<li class="item"><article>{sprite("laptop", 4, cls="item__sprite")}'
        f'<h3 class="item__name">{e(pr["name"])}</h3><p class="item__kind">{e(pr["kind"])}</p>'
        f'<p>{e(pr["desc"])}</p>'
        f'<dl class="meta">{dl([(lb["role"], pr["role"]), (lb["stack"], [t.strip() for t in pr["stack"].split(",")]), (lb["status"], pr["status"])])}</dl>'
        f'</article></li>'
        for pr in p["projects"])
    g = p["github"]
    return f"""<main id="main" class="screen">
  <h1 id="page-title">{e(p['h1'])}</h1>
  <p class="lead">{e(p['lead'])}</p>

  <section aria-labelledby="subjects-title" data-achievement="{e(p['subjectsTitle'])}">
    <h2 id="subjects-title">{e(p['subjectsTitle'])}</h2>
    <ul class="slots">
      {subjects}
    </ul>
  </section>

  <section aria-labelledby="progress-title" data-achievement="{e(p['progressTitle'])}">
    <h2 id="progress-title">{e(p['progressTitle'])}</h2>
    <ul class="slots">
      {progress}
    </ul>
  </section>

  <section aria-labelledby="projects-title" data-achievement="{e(p['projectsTitle'])}">
    <h2 id="projects-title">{e(p['projectsTitle'])}</h2>
    <ul class="items">
      {projects}
    </ul>
  </section>

  <aside class="panel github-card" aria-labelledby="github-title">
    {sprite('floppy', 4, cls='github-card__sprite')}
    <div>
      <h2 id="github-title">{e(g['title'])}</h2>
      <p>{e(g['text'])}</p>
      <p><a class="btn" href="{GITHUB}" rel="noopener noreferrer">{e(g['link'])}</a></p>
    </div>
  </aside>
</main>"""


def cards(items):
    return "\n      ".join(
        f'<li class="card">{sprite(it["sprite"], 4, cls="card__sprite")}<div>'
        f'<h3 class="card__name">{e(it["name"])}</h3>'
        f'<p>{e(it.get("meta") or it.get("text"))}</p></div></li>'
        for it in items)


def body_life(c):
    p = c["life"]
    sections = []
    for key, sid in (("achievements", "ach"), ("side", "side"), ("guild", "guild")):
        title = p[f"{key}Title"]
        sections.append(f"""<section aria-labelledby="{sid}-title" data-achievement="{e(title)}">
    <h2 id="{sid}-title">{e(title)}</h2>
    <ul class="cards">
      {cards(p[key])}
    </ul>
  </section>""")
    return f"""<main id="main" class="screen">
  <h1 id="page-title">{e(p['h1'])}</h1>
  <p class="lead">{e(p['lead'])}</p>

  {(chr(10) + chr(10) + '  ').join(sections)}
</main>"""


def body_plans(c):
    p = c["plans"]
    quests = "\n    ".join(
        f'<li class="quest quest--{q["kind"]}" data-achievement="{e(q["name"])}">'
        f'{sprite("scroll", 4, cls="quest__sprite")}<div>'
        f'<p class="badge badge--{q["kind"]}"><span class="sr-only">{e(p["statusLabel"])}: </span>{e(q["status"])}</p>'
        f'<h2 class="quest__name">{e(q["name"])}</h2><p>{e(q["text"])}</p></div></li>'
        for q in p["quests"])
    return f"""<main id="main" class="screen">
  <h1 id="page-title">{e(p['h1'])}</h1>
  <p class="lead">{e(p['lead'])}</p>
  <ol class="quests">
    {quests}
  </ol>
</main>"""


def body_contact(c):
    p = c["contact"]
    f = p["form"]

    def field(fid, label, control):
        return (f'<div class="field"><label for="f-{fid}">{e(label)}</label>{control}'
                f'<p class="field__error" id="f-{fid}-err" hidden></p></div>')

    common = 'required aria-describedby="form-hint f-{0}-err"'
    name = field("name", f["name"], f'<input id="f-name" name="name" type="text" autocomplete="name" '
                 f'{common.format("name")} data-err-required="{e(f["errName"])}">')
    email = field("email", f["email"], f'<input id="f-email" name="email" type="email" autocomplete="email" '
                  f'{common.format("email")} data-err-required="{e(f["errEmailEmpty"])}" '
                  f'data-err-format="{e(f["errEmailFormat"])}">')
    message = field("message", f["message"], f'<textarea id="f-message" name="message" rows="6" minlength="10" '
                    f'{common.format("message")} data-err-required="{e(f["errMessage"])}" '
                    f'data-err-min="{e(f["errMessage"])}"></textarea>')
    return f"""<main id="main" class="screen">
  <h1 id="page-title">{e(p['h1'])}</h1>
  <p class="lead">{e(p['lead'])}</p>

  <div class="save-grid">
    <section class="panel" aria-labelledby="links-title" data-achievement="{e(p['linksTitle'])}">
      {sprite('floppy', 4, cls='panel__sprite')}
      <h2 id="links-title">{e(p['linksTitle'])}</h2>
      <ul class="links">
        <li><span class="links__label">{e(p['emailLabel'])}</span> <a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><span class="links__label">{e(p['linkedinLabel'])}</span> <a href="{LINKEDIN}" rel="noopener noreferrer">linkedin.com/in/bakhyt-assan</a></li>
        <li><span class="links__label">{e(p['githubLabel'])}</span> <a href="{GITHUB}" rel="noopener noreferrer">github.com/Assan-Bakhyt</a></li>
        <li><span class="links__label">{e(p['telegramLabel'])}</span> <a href="{TELEGRAM}" rel="noopener noreferrer">@Sandew</a></li>
      </ul>
    </section>

    <section class="panel" aria-labelledby="form-title">
      <h2 id="form-title">{e(p['formTitle'])}</h2>
      <p class="form__hint" id="form-hint">{e(f['hint'])}</p>
      <form class="form" action="mailto:{EMAIL}" method="post" enctype="text/plain" data-contact-form
        data-to="{EMAIL}" data-subject="{e(f['subject'])}" data-sent="{e(f['sent'])}">
        {name}
        {email}
        {message}
        <button class="btn btn--start" type="submit"><span class="btn__cursor" aria-hidden="true">▶</span> {e(f['submit'])}</button>
        <p class="form__status" data-form-status role="status"></p>
      </form>
    </section>
  </div>

  <section class="panel privacy" id="privacy" aria-labelledby="privacy-title">
    <h2 id="privacy-title">{e(p['privacyTitle'])}</h2>
    <p>{e(p['privacy'])}</p>
  </section>
</main>"""


BODIES = {"index": body_index, "education": body_education, "portfolio": body_portfolio,
          "life": body_life, "plans": body_plans, "contact": body_contact}


# ------------------------------------------------------- root pages (no lang dir)

def root_index():
    en = CONTENT["en"]
    alternates = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{l}/index.html">' for l in LANGS)
    css = "\n".join(f'<link rel="stylesheet" href="assets/css/{n}.css">' for n in CSS)
    menu = "\n      ".join(
        f'<li><a href="{l}/index.html" hreflang="{l}" lang="{l}">{e(CONTENT[l]["name"])}</a></li>' for l in LANGS)
    names = " · ".join(e(CONTENT[l]["index"]["h1"]) for l in LANGS)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{names}</title>
<meta name="description" content="{e(en['index']['description'])}">
{alternates}
<link rel="icon" href="assets/sprites/star.svg" type="image/svg+xml">
{css}
<script src="assets/js/{THEME_JS}.js"></script>
<script src="assets/js/feature-start-menu.js" defer></script>
</head>
<body class="page-start">
<main id="main" class="screen screen--start">
  <img class="sprite portrait" src="assets/sprites/avatar.svg" alt="" width="128" height="128" aria-hidden="true">
  <h1 class="title-screen__name">{e(en['index']['h1'])}</h1>
  <p class="start-prompt"><span lang="kk">Тілді таңдаңыз</span> <span lang="ru">Выберите язык</span> <span lang="en">Choose a language</span></p>
  <nav aria-label="Тіл · Язык · Language">
    <ul class="start-menu" data-start-menu>
      {menu}
    </ul>
  </nav>
  <p class="start-help"><span aria-hidden="true">↑ ↓</span> Enter</p>
</main>
</body>
</html>
"""


def not_found():
    css = "\n".join(f'<link rel="stylesheet" href="/assets/css/{n}.css">' for n in CSS)
    blocks = "\n    ".join(
        f'<li lang="{l}"><p>{e(CONTENT[l]["notFound"]["text"])}</p>'
        f'<a class="btn" href="/{l}/index.html"><span class="btn__cursor" aria-hidden="true">▶</span> '
        f'{e(CONTENT[l]["notFound"]["continue"])}</a></li>' for l in LANGS)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>GAME OVER — 404</title>
<meta name="description" content="Page not found. Бет табылмады. Страница не найдена.">
<meta name="robots" content="noindex">
<link rel="icon" href="/assets/sprites/star.svg" type="image/svg+xml">
{css}
<script src="/assets/js/{THEME_JS}.js"></script>
</head>
<body class="page-404">
<main id="main" class="screen screen--start">
  <img class="sprite portrait" src="/assets/sprites/bug.svg" alt="" width="96" height="96" aria-hidden="true">
  <h1 class="game-over">GAME OVER</h1>
  <p class="start-prompt">CONTINUE?</p>
  <ul class="continue-list">
    {blocks}
  </ul>
</main>
</body>
</html>
"""


ASSET_REF = re.compile(r'(src|href)="((?:\.\./|/)?assets/[^"?#]+)"')


def versioned(page_path, html):
    """DEF-08: add ?v=<content hash> to every link to our own CSS, JS and images.

    The host lets browsers keep CSS for a day and images for a week (.htaccess). After a
    re-upload a returning visitor would get new HTML with old CSS. When a file changes, its
    hash changes, so the browser sees a new address and downloads it; unchanged files stay cached.
    """
    def add_hash(m):
        ref = m.group(2)
        file = SITE / ref.lstrip("/") if ref.startswith("/") else (page_path.parent / ref).resolve()
        digest = hashlib.md5(file.read_bytes()).hexdigest()[:8]   # a fingerprint, not security
        return f'{m.group(1)}="{ref}?v={digest}"'
    return ASSET_REF.sub(add_hash, html)


def write(path, html):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.suffix == ".html":
        html = versioned(path, html)
    path.write_text(html, encoding="utf-8", newline="\n")


CONTENT = {l: json.loads((ROOT / "content" / f"{l}.json").read_text(encoding="utf-8")) for l in LANGS}


def sitemap(base):
    """sitemap.xml with every language page and its hreflang alternates (needs the public URL)."""
    urls = []
    for page in PAGES:
        alts = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{l}" href="{base}/{l}/{page}.html"/>' for l in LANGS)
        for l in LANGS:
            urls.append(f"  <url>\n    <loc>{base}/{l}/{page}.html</loc>{alts}\n  </url>")
    urls.insert(0, f"  <url>\n    <loc>{base}/</loc>\n  </url>")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n")


def main():
    # Optional: python3 tools/build.py --base-url https://<live-url>  → also writes sitemap.xml
    base = sys.argv[sys.argv.index("--base-url") + 1].rstrip("/") if "--base-url" in sys.argv else None
    count = 0
    for l in LANGS:
        c = CONTENT[l]
        for page in PAGES:
            title = c[page]["title"]
            desc = c[page]["description"]
            html = head(c, page, title, desc) + "\n" + header(c, page) + "\n" + BODIES[page](c) + "\n" + footer(c)
            write(SITE / l / f"{page}.html", html)
            count += 1
    write(SITE / "index.html", root_index())
    write(SITE / "404.html", not_found())
    robots = "User-agent: *\nAllow: /\n"
    if base:
        write(SITE / "sitemap.xml", sitemap(base))
        robots += f"Sitemap: {base}/sitemap.xml\n"
    write(SITE / "robots.txt", robots)
    print(f"built {count} language pages + index.html + 404.html" + (" + sitemap.xml" if base else ""))


if __name__ == "__main__":
    main()
