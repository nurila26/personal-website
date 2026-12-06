#!/usr/bin/env python3
"""Automated checks for the built site in dist/ (T6).

Static checks (no browser): HTML structure, lang/charset, titles, links, alt text,
private-data patterns, mixed-alphabet typos, page weight.
Browser checks (Playwright + Chrome): language switching, root redirect, mobile menu,
horizontal overflow, keyboard skip link, contrast of key colour pairs, 404 page.

Usage:  python3 build.py && python3 tests/check_site.py [--browser]
Exit code 0 = all checks passed.
"""
from __future__ import annotations

import functools
import http.server
import re
import sys
import threading
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
LANGS = ["kk", "ru", "en"]
PAGES = ["index", "education", "portfolio", "activities", "plans", "contact"]
results: list[tuple[str, str, bool, str]] = []


def check(test_id: str, name: str, ok: bool, detail: str = "") -> None:
    results.append((test_id, name, ok, detail))


class Page(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.lang = None
        self.charset = False
        self.viewport = False
        self.title = ""
        self._in_title = False
        self.h1 = 0
        self.links: list[str] = []
        self.imgs_no_alt = 0
        self.ids: list[str] = []
        self.text: list[str] = []
        self.skip = False
        self.blank_without_noopener = 0
        self.description = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "meta":
            if a.get("charset", "").lower() == "utf-8":
                self.charset = True
            if a.get("name") == "viewport":
                self.viewport = True
            if a.get("name") == "description" and a.get("content"):
                self.description = True
        elif tag == "title":
            self._in_title = True
        elif tag == "h1":
            self.h1 += 1
        elif tag == "a":
            href = a.get("href", "")
            self.links.append(href)
            if "skip-link" in a.get("class", ""):
                self.skip = True
            if a.get("target") == "_blank" and "noopener" not in a.get("rel", ""):
                self.blank_without_noopener += 1
        elif tag == "img" and "alt" not in a:
            self.imgs_no_alt += 1

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        self.text.append(data)


def parse(path: Path) -> Page:
    p = Page()
    p.feed(path.read_text(encoding="utf-8"))
    return p


def static_checks() -> None:
    files = {(l, pg): DIST / l / ("index.html" if pg == "index" else f"{pg}.html") for l in LANGS for pg in PAGES}
    missing = [str(f) for f in files.values() if not f.exists()]
    check("T-01", "All 18 language pages exist", not missing, ", ".join(missing))

    parsed = {k: parse(f) for k, f in files.items() if f.exists()}

    bad_lang = [f"{l}/{pg}={p.lang}" for (l, pg), p in parsed.items() if p.lang != l]
    no_charset = [f"{l}/{pg}" for (l, pg), p in parsed.items() if not p.charset]
    check("T-02", "<html lang> matches folder and UTF-8 declared", not bad_lang and not no_charset,
          f"lang: {bad_lang} charset: {no_charset}")

    titles = {}
    problems = []
    for (l, pg), p in parsed.items():
        if p.h1 != 1:
            problems.append(f"{l}/{pg} h1={p.h1}")
        if not p.title.strip() or not p.description or not p.viewport:
            problems.append(f"{l}/{pg} title/description/viewport")
        titles.setdefault(l, set()).add(p.title)
    dup = [l for l, t in titles.items() if len(t) != len(PAGES)]
    check("T-03", "Unique titles, one <h1>, meta description and viewport on every page", not problems and not dup,
          f"{problems} duplicate titles in {dup}")

    broken = []
    for (l, pg), p in parsed.items():
        base = files[(l, pg)].parent
        for href in p.links:
            if href.startswith(("http://", "https://", "mailto:")):
                continue
            target, _, frag = href.partition("#")
            dest = (base / target).resolve() if target else files[(l, pg)]
            if not dest.exists():
                broken.append(f"{l}/{pg} -> {href}")
            elif frag and frag not in parse(dest).ids:
                broken.append(f"{l}/{pg} -> {href} (no #{frag})")
    check("T-04", "All internal links and anchors resolve", not broken, "; ".join(broken[:10]))

    switch_ok = []
    for (l, pg), p in parsed.items():
        fname = files[(l, pg)].name
        for other in LANGS:
            if other != l and f"../{other}/{fname}" not in p.links:
                switch_ok.append(f"{l}/{pg} missing ../{other}/{fname}")
    check("T-05", "Language switcher on every page points to the same page in other languages", not switch_ok,
          "; ".join(switch_ok[:5]))

    nav_bad = [f"{l}/{pg}" for (l, pg), p in parsed.items()
               if not all(("index.html" if x == "index" else f"{x}.html") in p.links for x in PAGES)]
    check("T-06", "Main navigation with all 6 pages on every page", not nav_bad, str(nav_bad))

    a11y = [f"{l}/{pg}" for (l, pg), p in parsed.items() if p.imgs_no_alt or not p.skip or p.blank_without_noopener]
    check("T-07", "Skip link, alt on images, target=_blank links have rel=noopener", not a11y, str(a11y))

    all_text = {k: " ".join(p.text) for k, p in parsed.items()}
    patterns = {
        "phone": r"(\+7|8)[\s(-]*7\d{2}[\s)-]*\d{3}[\s-]*\d{2}[\s-]*\d{2}",
        "IIN (12 digits)": r"\b\d{12}\b",
        "GPA/grade": r"\bGPA\b|\bгрейд|\bбаға(лар)?\s*:\s*\d",
    }
    leaks = [f"{l}/{pg}: {name}" for (l, pg), t in all_text.items() for name, rx in patterns.items() if re.search(rx, t)]
    check("T-08", "No phone numbers, ID numbers or grades on any page (privacy)", not leaks, str(leaks))

    mixed = []
    word = re.compile(r"[A-Za-zА-Яа-яЁёӘәҒғҚқҢңӨөҰұҮүҺһІі]+")
    for (l, pg), t in all_text.items():
        for w in word.findall(t):
            if re.search(r"[A-Za-z]", w) and re.search(r"[А-Яа-яЁёӘәҒғҚқҢңӨөҰұҮүҺһІі]", w):
                mixed.append(f"{l}/{pg}: '{w}'")
    check("T-09", "No words that mix Latin and Cyrillic letters (translation typos)", not mixed, "; ".join(sorted(set(mixed))))

    placeholder = [f"{l}/{pg}" for (l, pg), t in all_text.items() if re.search(r"TODO|lorem ipsum|\{\{|\}\}", t, re.I)]
    check("T-10", "No placeholder text", not placeholder, str(placeholder))

    kk_letters = set("әғқңөұүһі")
    kk_text = " ".join(t for (l, _), t in all_text.items() if l == "kk").lower()
    present = {c for c in kk_letters if c in kk_text}
    check("T-11", "Kazakh-specific letters present in Kazakh pages (UTF-8 intact)", len(present) >= 7,
          f"found {''.join(sorted(present))}")

    # Real page weight: the HTML plus every local file it references (CSS, JS, images, photos).
    weights = {}
    for (l, pg), f in files.items():
        html_text = f.read_text(encoding="utf-8")
        refs = set(re.findall(r'(?:src|href)="(\.\./assets/[^"?#]+)', html_text))
        total = f.stat().st_size + sum((f.parent / r).resolve().stat().st_size for r in refs)
        weights[f"{l}/{pg}"] = total
    heaviest = max(weights, key=weights.get)
    check("T-12", "Page weight (HTML + all files it loads) < 600 KB on every page", weights[heaviest] < 600_000,
          f"heaviest {heaviest} = {weights[heaviest] / 1024:.0f} KB")

    ht = (DIST / ".htaccess").read_text(encoding="utf-8")
    check("T-13", ".htaccess forces HTTPS, UTF-8 and custom 404",
          "RewriteCond %{HTTPS} off" in ht and "AddDefaultCharset UTF-8" in ht and "ErrorDocument 404" in ht)

    secrets = []
    for f in ROOT.rglob("*"):
        if f.is_file() and f != Path(__file__).resolve() and ".git" not in f.parts and "node_modules" not in f.parts and f.suffix in {".py", ".js", ".json", ".html", ".md", ".css", ".txt", ""}:
            try:
                txt = f.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            if re.search(r"(api[_-]?key|secret|password)\s*[:=]\s*['\"][^'\"]{6,}", txt, re.I) or "BEGIN PRIVATE KEY" in txt:
                secrets.append(str(f.relative_to(ROOT)))
    check("T-14", "No secrets committed in the repository", not secrets, str(secrets))


def contrast(c1: str, c2: str) -> float:
    def lum(h: str) -> float:
        h = h.lstrip("#")
        rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
        rgb = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
        return 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]
    a, b = sorted([lum(c1), lum(c2)], reverse=True)
    return (a + 0.05) / (b + 0.05)


def contrast_checks() -> None:
    css = (DIST / "assets" / "style.css").read_text(encoding="utf-8")
    root = css[css.index(":root {"):css.index("}", css.index(":root {"))]
    light = css[css.index(':root[data-theme="light"]'):css.index("}", css.index(':root[data-theme="light"]'))]
    var = dict(re.findall(r"--([\w-]+):\s*(#[0-9a-fA-F]{6})", root))
    lvar = dict(re.findall(r"--([\w-]+):\s*(#[0-9a-fA-F]{6})", light))
    pairs = [("ink", "paper"), ("ink-soft", "paper"), ("accent", "paper"), ("ink-soft", "card"),
             ("accent", "card"), ("ink-soft", "paper-2"), ("accent", "paper-2")]
    low = [f"{a}/{b}={contrast(var[a], var[b]):.2f}" for a, b in pairs if contrast(var[a], var[b]) < 4.5]
    low += [f"light {a}/{b}={contrast(lvar[a], lvar[b]):.2f}" for a, b in pairs if contrast(lvar[a], lvar[b]) < 4.5]
    check("T-15", "Text colour pairs meet WCAG AA contrast 4.5:1 (dark and light theme)", not low,
          ("dark: " + ", ".join(f"{a}/{b}={contrast(var[a], var[b]):.1f}" for a, b in pairs)
           + " | light: " + ", ".join(f"{a}/{b}={contrast(lvar[a], lvar[b]):.1f}" for a, b in pairs)) if not low else str(low))


def browser_checks(base: str | None = None) -> None:
    from playwright.sync_api import sync_playwright
    if base is None:
        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(DIST))
        handler.log_message = lambda *a, **k: None
        srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8766), handler)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        base = "http://127.0.0.1:8766"
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])

        ctx = b.new_context(viewport={"width": 1366, "height": 900}, locale="en-US")
        pg = ctx.new_page()
        pg.goto(f"{base}/en/education.html")
        pg.click(".lang-switch a[data-lang='kk']")
        pg.wait_for_load_state()
        ok = pg.url.endswith("/kk/education.html") and pg.evaluate("document.documentElement.lang") == "kk"
        check("T-16", "AC-02: EN Education → click ҚАЗ → KK Education with lang=kk", ok, pg.url)

        pg.click(".lang-switch a[data-lang='ru']")
        pg.wait_for_load_state()
        pg.goto(f"{base}/")
        pg.wait_for_url(re.compile(r".*/ru/index\.html"), timeout=5000)
        check("T-17", "AC-03: after choosing RU, root URL opens Russian home", pg.url.endswith("/ru/index.html"), pg.url)

        ctx2 = b.new_context(viewport={"width": 1366, "height": 900}, locale="ru-RU")
        pg2 = ctx2.new_page()
        pg2.goto(f"{base}/")
        pg2.wait_for_url(re.compile(r".*/(kk|ru|en)/index\.html"), timeout=5000)
        check("T-18", "FR-09: first visit with Russian browser opens /ru/", pg2.url.endswith("/ru/index.html"), pg2.url)
        ctx2.close()

        pg.goto(f"{base}/en/index.html")
        pg.keyboard.press("Tab")
        focused = pg.evaluate("document.activeElement.className")
        visible = pg.evaluate("document.activeElement.getBoundingClientRect().top >= 0")
        check("T-19", "AC-06: first Tab focuses visible 'Skip to content' link", "skip-link" in focused and visible, focused)

        # The local server has no ErrorDocument, so the 404 page content is checked directly;
        # the Apache redirect itself is checked manually on the deployed site (M-06).
        pg.goto(f"{base}/404.html")
        n = pg.locator(".err-block").count()
        links = pg.locator(".err-block a").count()
        check("T-20", "AC-09: 404 page has 3 language blocks with home links", n == 3 and links == 3, f"{n} blocks")

        mob = b.new_context(viewport={"width": 375, "height": 812}, has_touch=True, is_mobile=True)
        m = mob.new_page()
        overflow = []
        for l in LANGS:
            for name in PAGES:
                m.goto(f"{base}/{l}/{'index' if name == 'index' else name}.html")
                if m.evaluate("document.documentElement.scrollWidth > window.innerWidth"):
                    overflow.append(f"{l}/{name}")
        check("T-21", "NFR-01: no horizontal scroll at 375 px on all 18 pages", not overflow, str(overflow))

        m.goto(f"{base}/kk/index.html")
        hidden_before = not m.locator("#site-nav").is_visible()
        m.click(".menu-toggle")
        shown = m.locator("#site-nav").is_visible()
        expanded = m.get_attribute(".menu-toggle", "aria-expanded")
        heights = m.eval_on_selector_all("#site-nav a", "els => els.map(e => e.getBoundingClientRect().height)")
        ok = hidden_before and shown and expanded == "true" and min(heights) >= 44
        check("T-22", "AC-05: mobile menu opens, aria-expanded=true, tap targets ≥ 44 px", ok,
              f"hidden={hidden_before} shown={shown} expanded={expanded} min_h={min(heights):.0f}")

        sm = b.new_context(viewport={"width": 320, "height": 640})
        s = sm.new_page()
        wide = []
        for l in LANGS:
            for name in PAGES:
                s.goto(f"{base}/{l}/{name}.html")
                if s.evaluate("document.documentElement.scrollWidth > window.innerWidth"):
                    wide.append(f"{l}/{name}")
        check("T-23", "NFR-01: no horizontal scroll at 320 px on all 18 pages", not wide, str(wide))

        nojs = b.new_context(java_script_enabled=False, viewport={"width": 375, "height": 812})
        n = nojs.new_page()
        n.goto(f"{base}/en/plans.html")
        check("T-24", "Graceful failure: without JavaScript nav is visible and content readable",
              n.locator("#site-nav").is_visible() and n.locator("h1").is_visible())

        tp = ctx.new_page()
        tp.goto(f"{base}/ru/education.html")
        before = tp.evaluate("document.documentElement.getAttribute('data-theme')")
        tp.click(".theme-toggle")
        tp.goto(f"{base}/kk/plans.html")
        after = tp.evaluate("document.documentElement.getAttribute('data-theme')")
        pressed = tp.get_attribute(".theme-toggle", "aria-pressed")
        check("T-27", "Theme switch: dark by default, light is applied and remembered on other pages",
              before is None and after == "light" and pressed == "true", f"before={before} after={after} pressed={pressed}")

        pc = b.new_context(viewport={"width": 1366, "height": 900}).new_page()
        pc.goto(f"{base}/en/index.html"); pc.wait_for_timeout(600)
        has_pond = pc.evaluate("!!document.querySelector('canvas.pond')")
        rm = b.new_context(viewport={"width": 1366, "height": 900}, reduced_motion="reduce").new_page()
        rm.goto(f"{base}/en/index.html"); rm.wait_for_timeout(600)
        rm_pond = rm.evaluate("!!document.querySelector('canvas.pond')")
        check("T-28", "Pond animation runs normally and is switched off for prefers-reduced-motion",
              has_pond and not rm_pond, f"normal={has_pond} reduced={rm_pond}")

        tall = []
        for w in (1366, 1200):
            hp = b.new_context(viewport={"width": w, "height": 800}).new_page()
            for l in LANGS:
                hp.goto(f"{base}/{l}/index.html")
                if hp.eval_on_selector(".site-header", "e => e.offsetHeight") > 80:
                    tall.append(f"{l}@{w}")
        check("T-26", "Desktop header fits on one line in every language (1200, 1366 px)", not tall, str(tall))

        errors: list[str] = []
        c = ctx.new_page()
        c.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
        c.on("pageerror", lambda e: errors.append(str(e)))
        for l in LANGS:
            for name in PAGES:
                c.goto(f"{base}/{l}/{name}.html")
        check("T-25", "No JavaScript console errors on 18 pages", not errors, "; ".join(errors[:3]))
        b.close()


def main() -> int:
    if not DIST.exists():
        sys.exit("dist/ not found — run `python3 build.py` first")
    static_checks()
    contrast_checks()
    if "--browser" in sys.argv:
        idx = sys.argv.index("--browser")
        base = sys.argv[idx + 1] if len(sys.argv) > idx + 1 else None
        browser_checks(base)
    width = max(len(r[1]) for r in results)
    failed = 0
    for tid, name, ok, detail in results:
        failed += not ok
        print(f"{'PASS' if ok else 'FAIL'}  {tid}  {name:<{width}}  {detail if (detail and (not ok or tid in {'T-11','T-12','T-15'})) else ''}")
    print(f"\n{len(results) - failed}/{len(results)} checks passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
