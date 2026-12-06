#!/usr/bin/env python3
"""Static site generator for Nurila Ongarova's personal website.

Reads one JSON file per language from content/ and writes plain HTML pages
into dist/<lang>/. Assets from src/ are copied unchanged.
No external dependencies: run with `python3 build.py`.
"""
from __future__ import annotations

import html
import json
import os
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / "content"
SRC = ROOT / "src"
DIST = ROOT / "dist"

# Order of languages in the switcher and order of pages in the navigation.
LANGS = ["kk", "ru", "en"]
PAGES = ["index", "education", "portfolio", "activities", "plans", "contact"]
SITE_URL = os.environ.get("SITE_URL", "https://nurila.free.je").rstrip("/")  # public HTTPS address
LAYOUTS = {"grid", "list", "timeline"}
SAFE_HREF = re.compile(r"^(https://|mailto:)|^[\w-]+\.html(#[\w-]+)?$")
SAFE_ID = re.compile(r"^[a-z][\w-]*$")


LOGO_MARK = (  # logo: thin monogram "N" on a navy tile with a sky-blue dot
    '<rect x="1" y="1" width="62" height="62" rx="12" fill="#142030" stroke="#5b7a99" stroke-width="2"/>'
    '<path d="M20 46V18l24 28V18" fill="none" stroke="#ece6da" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'
    '<circle cx="49" cy="45" r="3" fill="#9cc3e6"/>'
)

# Original illustration generated for this site (decorative): soft clouds in a blue sky, made with an
# SVG turbulence filter so they look natural rather than drawn.
_CLOUDS = [(150, 470, 170, 60), (420, 520, 230, 70), (760, 500, 210, 64), (1060, 470, 190, 58),
           (300, 140, 120, 34), (900, 170, 150, 40), (620, 90, 90, 26), (1180, 300, 130, 40), (40, 300, 110, 36)]
HERO_SKY = (
    '<svg class="hero__sky" viewBox="0 0 1200 640" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">'
    '<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#22598f"/>'
    '<stop offset=".55" stop-color="#3f7fb8"/><stop offset="1" stop-color="#8dbbe0"/></linearGradient>'
    '<filter id="cloud" x="-50%" y="-50%" width="200%" height="200%">'
    '<feTurbulence type="fractalNoise" baseFrequency=".011" numOctaves="5" seed="7" result="n"/>'
    '<feDisplacementMap in="SourceGraphic" in2="n" scale="90" xChannelSelector="R" yChannelSelector="G"/>'
    '<feGaussianBlur stdDeviation="9"/></filter>'
    '<filter id="cloudSoft" x="-50%" y="-50%" width="200%" height="200%">'
    '<feTurbulence type="fractalNoise" baseFrequency=".02" numOctaves="4" seed="3" result="n"/>'
    '<feDisplacementMap in="SourceGraphic" in2="n" scale="60" xChannelSelector="R" yChannelSelector="G"/>'
    '<feGaussianBlur stdDeviation="10"/></filter></defs>'
    '<rect width="1200" height="640" fill="url(#sky)"/>'
    '<g class="hero-cloud slow" filter="url(#cloudSoft)" fill="#ffffff" opacity=".35">'
    + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}"/>' for x, y, rx, ry in _CLOUDS[4:])
    + '</g><g class="hero-cloud" filter="url(#cloud)" fill="#ffffff" opacity=".92">'
    + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}"/>' for x, y, rx, ry in _CLOUDS[:4])
    + '</g><g filter="url(#cloud)" fill="#eaf3fb" opacity=".85">'
    '<ellipse cx="200" cy="620" rx="300" ry="60"/><ellipse cx="640" cy="640" rx="260" ry="50"/>'
    '<ellipse cx="1020" cy="615" rx="300" ry="64"/></g>'
    '</svg>'
)


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


def load_content() -> dict[str, dict]:
    data = {}
    for lang in LANGS:
        path = CONTENT / f"{lang}.json"
        with path.open(encoding="utf-8") as fh:
            data[lang] = json.load(fh)
    validate(data)
    return data


def validate(data: dict[str, dict]) -> None:
    """Fail the build if a translation is missing a page or a UI string."""
    reference = data["en"]
    errors = []
    for lang, doc in data.items():
        for key in reference["ui"]:
            if not doc["ui"].get(key):
                errors.append(f"{lang}: ui.{key} missing")
        for page in PAGES:
            if page not in doc["pages"]:
                errors.append(f"{lang}: page '{page}' missing")
                continue
            for field in ("nav", "title", "description", "h1"):
                if not doc["pages"][page].get(field):
                    errors.append(f"{lang}: pages.{page}.{field} missing")
            ref_sections = len(reference["pages"][page].get("sections", []))
            sections = len(doc["pages"][page].get("sections", []))
            if sections != ref_sections:
                errors.append(f"{lang}: pages.{page} has {sections} sections, en has {ref_sections}")
        for page in doc["pages"].values():
            for section in page.get("sections", []):
                if section.get("layout", "grid") not in LAYOUTS:
                    errors.append(f"{lang}: unknown layout {section.get('layout')!r}")
                if not SAFE_ID.match(section.get("id", "s1")):
                    errors.append(f"{lang}: unsafe section id {section.get('id')!r}")
                for item in section.get("items", []):
                    href = item.get("link", {}).get("href")
                    if href is not None and not SAFE_HREF.match(href):
                        errors.append(f"{lang}: unsafe or non-HTTPS link {href!r}")
        dump = json.dumps(doc, ensure_ascii=False)
        if "TODO" in dump or "lorem" in dump.lower():
            errors.append(f"{lang}: placeholder text found")
    if errors:
        sys.exit("Content validation failed:\n  " + "\n  ".join(errors))


def page_file(page: str) -> str:
    return "index.html" if page == "index" else f"{page}.html"


def render_item(item: dict, ui: dict) -> str:
    parts = ['<li class="card reveal">']
    if item.get("meta"):
        parts.append(f'<p class="card__meta">{esc(item["meta"])}</p>')
    parts.append(f'<h3 class="card__title">{esc(item["title"])}</h3>')
    if item.get("text"):
        parts.append(f'<p class="card__text">{esc(item["text"])}</p>')
    if item.get("tags"):
        tags = "".join(f"<li>{esc(t)}</li>" for t in item["tags"])
        parts.append(f'<ul class="tags" aria-label="{esc(ui["tags"])}">{tags}</ul>')
    if item.get("link"):
        link = item["link"]
        external = link["href"].startswith("https://")
        attrs = ' target="_blank" rel="noopener noreferrer"' if external else ""
        hint = f'<span class="visually-hidden"> ({esc(ui["new_tab"])})</span>' if external else ""
        parts.append(
            f'<a class="card__link" href="{esc(link["href"])}"{attrs}>{esc(link["label"])}{hint}'
            f'<span aria-hidden="true"> →</span></a>'
        )
    parts.append("</li>")
    return "".join(parts)


def render_sections(sections: list[dict], ui: dict) -> str:
    out = []
    for i, section in enumerate(sections):
        sid = section.get("id", f"s{i + 1}")
        out.append(f'<section class="section" aria-labelledby="{sid}">')
        out.append(f'<h2 id="{sid}" class="section__title reveal">{esc(section["heading"])}</h2>')
        if section.get("intro"):
            out.append(f'<p class="section__intro reveal">{esc(section["intro"])}</p>')
        if section.get("items"):
            layout = section.get("layout", "grid")
            items = "".join(render_item(it, ui) for it in section["items"])
            out.append(f'<ul class="cards cards--{esc(layout)}" role="list">{items}</ul>')
        out.append("</section>")
    return "\n".join(out)


def render_page(lang: str, page: str, data: dict[str, dict]) -> str:
    doc = data[lang]
    ui = doc["ui"]
    p = doc["pages"][page]
    fname = page_file(page)

    nav = []
    for key in PAGES:
        current = ' aria-current="page"' if key == page else ""
        nav.append(f'<li><a href="{page_file(key)}"{current}>{esc(doc["pages"][key]["nav"])}</a></li>')

    switch = []
    for other in LANGS:
        o = data[other]
        if other == lang:
            switch.append(
                f'<li><a href="{fname}" aria-current="true" lang="{other}" hreflang="{other}" '
                f'aria-label="{esc(o["language_short"])} — {esc(o["language_name"])}">{esc(o["language_short"])}</a></li>'
            )
        else:
            switch.append(
                f'<li><a href="../{other}/{fname}" lang="{other}" hreflang="{other}" data-lang="{other}" '
                f'aria-label="{esc(o["language_short"])} — {esc(o["language_name"])}">{esc(o["language_short"])}</a></li>'
            )

    alternates = "\n".join(
        f'<link rel="alternate" hreflang="{l}" href="{SITE_URL}/{l}/{fname}">' for l in LANGS
    ) + f'\n<link rel="alternate" hreflang="x-default" href="{SITE_URL}/">'

    lead = f'<p class="lead">{esc(p["lead"])}</p>' if p.get("lead") else ""
    if page == "index":
        head = render_hero(doc, p["h1"], lead) + f'<aside class="motto reveal" aria-label="{esc(doc["hero"]["motto_label"])}"><p>{esc(doc["hero"]["motto"])}</p></aside>'
    else:
        head = (f'<header class="page-head"><p class="eyebrow">{esc(doc["site_name"])} / {esc(p["nav"])}</p>'
                f'<h1>{esc(p["h1"])}</h1>{lead}</header>')


    return f"""<!DOCTYPE html>
<html lang="{lang}" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(p["title"])} · {esc(doc["site_name"])}</title>
<meta name="description" content="{esc(p["description"])}">
<meta name="author" content="{esc(doc["site_name"])}">
<meta property="og:title" content="{esc(p["title"])} · {esc(doc["site_name"])}">
<meta property="og:description" content="{esc(p["description"])}">
<meta property="og:locale" content="{esc(doc["og_locale"])}">
<meta property="og:url" content="{SITE_URL}/{lang}/{fname}">
<meta name="theme-color" content="#0d1520">
<link rel="canonical" href="{SITE_URL}/{lang}/{fname}">
{alternates}
<link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="../assets/style.css">
<script src="../assets/main.js"></script>
</head>
<body data-page="{page}">
<a class="skip-link" href="#main">{esc(ui["skip"])}</a>
<header class="site-header">
  <div class="wrap site-header__inner">
    <a class="brand" href="index.html" aria-label="{esc(doc["site_name"])} — {esc(doc["pages"]["index"]["nav"])}">
      <svg class="brand__mark" viewBox="0 0 64 64" aria-hidden="true" focusable="false">{LOGO_MARK}</svg>
      <span class="brand__name">{esc(doc["site_name"])}</span>
    </a>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-nav">
      <span class="menu-toggle__bars" aria-hidden="true"></span>
      <span class="menu-toggle__label">{esc(ui["menu"])}</span>
    </button>
    <div class="site-nav" id="site-nav">
      <nav aria-label="{esc(ui["nav_label"])}">
        <ul class="nav-list">{"".join(nav)}</ul>
      </nav>
      <nav aria-label="{esc(ui["lang_label"])}" class="lang-switch">
        <ul>{"".join(switch)}</ul>
      </nav>
    </div>
  </div>
</header>
<main id="main" tabindex="-1">
  <div class="wrap">
    {head}
    {render_sections(p.get("sections", []), ui)}
  </div>
</main>
<footer class="site-footer">
  <svg class="site-footer__wave" viewBox="0 0 1440 40" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path d="M0 22C120 6 240 6 360 18s240 22 360 10 240-26 360-18 240 22 360 14V40H0z"/></svg>
  <div class="wrap site-footer__inner">
    <p>© 2026 {esc(doc["site_name"])}. {esc(ui["footer"])}</p>
    <p><a href="contact.html#privacy">{esc(ui["privacy_link"])}</a> · <a href="https://github.com/nurila26" target="_blank" rel="noopener noreferrer">GitHub<span class="visually-hidden"> ({esc(ui["new_tab"])})</span></a></p>
  </div>
</footer>
</body>
</html>
"""


def render_hero(doc: dict, h1: str, lead: str) -> str:
    h = doc["hero"]
    facts = "".join(
        f'<li><span class="fact__value">{esc(f["value"])}</span><span class="fact__label">{esc(f["label"])}</span></li>'
        for f in h["facts"]
    )
    name = "".join(f"<span>{esc(part)}</span>" for part in h1.split(" ", 1))
    strip = "".join(
        f'<li><a href="{esc(it["link"]["href"])}"><span class="strip__num">{esc(it["meta"])}</span>'
        f'<span class="strip__title">{esc(it["title"])}</span></a></li>'
        for it in doc["pages"]["index"]["sections"][0]["items"][:4]
    )
    return f"""<section class="hero" aria-label="{esc(h["label"])}">
      <div class="hero__scene">
        <div class="hero__content">
          <p class="hero__kicker">{esc(h["kicker"])}</p>
          <h1>{name}</h1>
          <a class="cta" href="portfolio.html">{esc(doc["ui"]["cta"])}<span class="cta__arrow" aria-hidden="true"></span></a>
        </div>
        <nav class="strip" aria-label="{esc(doc["pages"]["index"]["sections"][0]["heading"])}"><ul>{strip}</ul></nav>
      </div>
      <div class="hero__intro">
        {lead}
        <ul class="facts reveal" role="list">{facts}</ul>
      </div>
    </section>"""


def render_404(data: dict[str, dict]) -> str:
    blocks = []
    for lang in LANGS:
        e = data[lang]["error404"]
        blocks.append(
            f'<section lang="{lang}" class="err-block"><h2>{esc(e["title"])}</h2>'
            f'<p>{esc(e["text"])}</p><p><a href="/{lang}/index.html">{esc(e["link"])}</a></p></section>'
        )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>404 · Nurila Ongarova</title>
<meta name="robots" content="noindex">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/style.css">
</head>
<body>
<main id="main" class="wrap err">
<p class="err__code" aria-hidden="true">404</p>
<h1>Page not found · <span lang="kk">Бет табылмады</span> · <span lang="ru">Страница не найдена</span></h1>
{"".join(blocks)}
</main>
</body>
</html>
"""


def render_root(data: dict[str, dict]) -> str:
    links = "".join(
        f'<li><a href="{l}/index.html" lang="{l}" hreflang="{l}" data-lang="{l}">{esc(data[l]["language_name"])}</a></li>'
        for l in LANGS
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Nurila Ongarova</title>
<meta name="description" content="Personal website of Nurila Ongarova, Information Systems student at KBTU.">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/style.css">
<script src="assets/root.js"></script>
</head>
<body>
<main id="main" class="wrap err">
<h1>Nurila Ongarova</h1>
<p><span lang="kk">Тілді таңдаңыз</span> · <span lang="ru">Выберите язык</span> · <span lang="en">Choose a language</span></p>
<ul class="lang-pick">{links}</ul>
</main>
</body>
</html>
"""


def build() -> None:
    data = load_content()
    if DIST.exists():
        shutil.rmtree(DIST)
    shutil.copytree(SRC, DIST)
    for lang in LANGS:
        out = DIST / lang
        out.mkdir(parents=True, exist_ok=True)
        for page in PAGES:
            (out / page_file(page)).write_text(render_page(lang, page, data), encoding="utf-8")
    (DIST / "404.html").write_text(render_404(data), encoding="utf-8")
    (DIST / "index.html").write_text(render_root(data), encoding="utf-8")
    count = len(LANGS) * len(PAGES) + 2
    print(f"Built {count} HTML files into {DIST.relative_to(ROOT)}/")


if __name__ == "__main__":
    build()
