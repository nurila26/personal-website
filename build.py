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


LOTUS_MARK = (
    '<rect width="64" height="64" rx="18" fill="#1c2f4d"/><g transform="translate(32 44)">'
    '<path d="M0 0C-16-4-24-14-24-20C-14-20-5-12 0 0z" fill="#f6dde4"/>'
    '<path d="M0 0C16-4 24-14 24-20C14-20 5-12 0 0z" fill="#f6dde4"/>'
    '<path d="M0 0C-9-8-11-20-7-30C-2-22 1-10 0 0z" fill="#e7a9b9"/>'
    '<path d="M0 0C9-8 11-20 7-30C2-22-1-10 0 0z" fill="#e7a9b9"/>'
    '<path d="M0 0C-5-10-5-24 0-34C5-24 5-10 0 0z" fill="#d98ca0"/></g>'
    '<path d="M12 50q5-3 10 0t10 0 10 0 10 0" stroke="#7fa88c" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
)

# Original illustration drawn for this site: lotus on a mountain lake at dusk (decorative).
HERO_ART = """<svg viewBox="0 0 400 360" focusable="false">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b2b4d"/><stop offset=".55" stop-color="#6b5a86"/><stop offset=".85" stop-color="#e79aaf"/><stop offset="1" stop-color="#f7c9b8"/></linearGradient>
    <linearGradient id="lake" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b4f78"/><stop offset="1" stop-color="#0f1c30"/></linearGradient>
    <linearGradient id="petalA" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#fbe4ea"/><stop offset="1" stop-color="#f2a7bb"/></linearGradient>
    <linearGradient id="petalB" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#f8d2dc"/><stop offset="1" stop-color="#e2809b"/></linearGradient>
    <radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd9e2" stop-opacity=".75"/><stop offset="1" stop-color="#ffd9e2" stop-opacity="0"/></radialGradient>
    <clipPath id="frame"><path d="M0 334V170C0 76 90 0 200 0s200 76 200 170v164a26 26 0 0 1-26 26H26A26 26 0 0 1 0 334z"/></clipPath>
  </defs>
  <g clip-path="url(#frame)">
    <rect width="400" height="360" fill="url(#sky)"/>
    <g fill="#fff"><circle class="twinkle" cx="80" cy="60" r="1.6"/><circle class="twinkle" cx="130" cy="34" r="1.2"/><circle class="twinkle" cx="260" cy="46" r="1.5"/><circle class="twinkle" cx="320" cy="82" r="1.1"/><circle class="twinkle" cx="190" cy="70" r="1"/><circle class="twinkle" cx="350" cy="120" r="1.3"/><circle class="twinkle" cx="52" cy="112" r="1"/></g>
    <path class="twinkle" d="M300 38l3 8 8 3-8 3-3 8-3-8-8-3 8-3z" fill="#fff"/>
    <circle cx="282" cy="168" r="26" fill="#ffd7cf" opacity=".9"/>
    <path d="M0 200L52 140l40 34 58-76 54 62 38-30 60 66 40-30 58 44v40H0z" fill="#3a4d74"/>
    <path d="M0 214l70-48 46 32 50-36 60 44 46-26 62 40 66-24v40H0z" fill="#25385a"/>
    <rect y="206" width="400" height="154" fill="url(#lake)"/>
    <path d="M262 212h40l-6 10h-28zM268 230h28l-4 8h-20zM274 248h16l-2 6h-12z" fill="#ffd7cf" opacity=".45"/>
    <path class="wave-a" d="M-20 236q30-8 60 0t60 0 60 0 60 0 60 0 60 0 60 0 60 0" stroke="#8fa9d6" stroke-width="2" fill="none" stroke-linecap="round" opacity=".45"/>
    <path class="wave-b" d="M-20 280q25-7 50 0t50 0 50 0 50 0 50 0 50 0 50 0 50 0 50 0" stroke="#8fa9d6" stroke-width="2" fill="none" stroke-linecap="round" opacity=".35"/>
    <path class="wave-a" d="M-20 324q35-8 70 0t70 0 70 0 70 0 70 0 70 0" stroke="#8fa9d6" stroke-width="2" fill="none" stroke-linecap="round" opacity=".25"/>
    <ellipse cx="70" cy="296" rx="48" ry="14" fill="#2f5a4a"/><path d="M70 296l42 2-34 10z" fill="#132238"/>
    <ellipse cx="334" cy="318" rx="40" ry="12" fill="#376653"/><path d="M334 318l-38-2 32 10z" fill="#132238"/>
    <ellipse cx="200" cy="230" rx="120" ry="70" fill="url(#glow)"/>
    <g class="lotus-float">
      <ellipse cx="200" cy="270" rx="80" ry="16" fill="#2f5a4a"/>
      <ellipse cx="200" cy="267" rx="72" ry="12" fill="#4a7d63"/>
      <g transform="translate(200 264)">
        <path d="M0 0C-50-4-86-30-92-54C-58-52-22-30 0 0z" fill="url(#petalA)"/>
        <path d="M0 0C50-4 86-30 92-54C58-52 22-30 0 0z" fill="url(#petalA)"/>
        <path d="M0 0C-36-14-54-52-48-86C-26-66-6-36 0 0z" fill="url(#petalA)"/>
        <path d="M0 0C36-14 54-52 48-86C26-66 6-36 0 0z" fill="url(#petalA)"/>
        <path d="M0 0C-24-22-30-64-18-104C-4-76 4-40 0 0z" fill="url(#petalB)"/>
        <path d="M0 0C24-22 30-64 18-104C4-76-4-40 0 0z" fill="url(#petalB)"/>
        <path d="M0 0C-14-30-14-80 0-118C14-80 14-30 0 0z" fill="#e2809b"/>
        <path d="M0-6C-4-34-4-70 0-100C4-70 4-34 0-6z" fill="#fbe4ea" opacity=".55"/>
      </g>
    </g>
  </g>
</svg>"""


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
        head = f'<header class="page-head"><h1>{esc(p["h1"])}</h1>{lead}</header>'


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
<meta name="theme-color" content="#0d1726">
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
      <svg class="brand__mark" viewBox="0 0 64 64" aria-hidden="true" focusable="false">{LOTUS_MARK}</svg>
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
    return f"""<section class="hero" aria-label="{esc(h["label"])}">
      <div class="hero__text">
        <p class="hero__kicker">{esc(h["kicker"])}</p>
        <h1>{esc(h1)}</h1>
        {lead}
        <ul class="facts reveal" role="list">{facts}</ul>
      </div>
      <figure class="hero__art" aria-hidden="true">{HERO_ART}</figure>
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
