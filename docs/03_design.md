# T3. Software design

## 1. Sitemap

```
/                      root: redirects to saved language → browser language → kk
├── kk/  ├── ru/  ├── en/          (same six pages in each language)
│   ├── index.html       Home       — intro, key facts, language selector, section cards
│   ├── education.html   Education  — KBTU (major, year), previous school
│   ├── portfolio.html   Portfolio  — completed subjects, projects
│   ├── activities.html  Activities — hobbies, achievements, extracurricular
│   ├── plans.html       Plans      — study and career plans
│   └── contact.html     Contact    — professional links, privacy statement (#privacy)
├── 404.html             trilingual error page
└── assets/              style.css, main.js, favicon.svg
```

Every page links to every other page of the same language (main navigation) and to the
*same* page in the two other languages (language switcher).

## 2. Low-fidelity wireframes

Desktop (≥ 761 px):

```
+--------------------------------------------------------------------------+
| [NO] Nurila Ongarova    Home Education Portfolio Activities Plans Contact |
|                                                         ( ҚАЗ | РУС | ENG )|
+--------------------------------------------------------------------------+
|  ( Future analyst · Information Systems )        +--------------------+  |
|  +--------+ +--------+ +--------+                 |  ▂ ▃ ▅ ▆ █  /      |  |
|  | KBTU   | |3rd year| |   3    |                 |  bar chart (SVG)   |  |
|  +--------+ +--------+ +--------+                 +--------------------+  |
|  H1  Hi, I'm Nurila Ongarova                                             |
|  Lead paragraph ...                                                      |
|  H2  On this site                                                        |
|  +-----------+ +-----------+ +-----------+                               |
|  | card      | | card      | | card      |   (auto-fill grid ≥ 260 px)   |
|  +-----------+ +-----------+ +-----------+                               |
+--------------------------------------------------------------------------+
| © 2026 ...  Built as TSIS #01                     Privacy · GitHub        |
+--------------------------------------------------------------------------+
```

Mobile (≤ 760 px):

```
+---------------------------+        +---------------------------+
| [NO] Nurila…   [≡ Menu]   |  tap → | [NO] Nurila…   [✕ Menu]   |
+---------------------------+        | Home                      |
| ( Future analyst )        |        | Education                 |
| +---------+ +---------+   |        | Portfolio  ...            |
| | KBTU    | | 3rd yr  |   |        | ( ҚАЗ | РУС | ENG )       |
| +---------+ +---------+   |        +---------------------------+
| [ chart ]                 |
| H1 ...                    |
| +-----------------------+ |
| | card (1 column)       | |
| +-----------------------+ |
+---------------------------+
```

## 3. Architecture

**Style:** static website produced by a small build-time generator (a "static-site generator" pattern).

| Layer | Files | Responsibility |
|---|---|---|
| Content (data) | `content/kk.json`, `ru.json`, `en.json` | All visible text: navigation labels, page titles, meta descriptions, sections, UI strings |
| Generator (logic) | `build.py` | Loads and **validates** content (missing translations or placeholders stop the build), renders HTML templates, writes `dist/` |
| Presentation | `src/assets/style.css` | Mobile-first responsive layout, colours, focus styles, animations |
| Behaviour | `src/assets/main.js` | Progressive enhancement only: mobile menu, remember language, reveal animation |
| Server config | `src/.htaccess` | HTTPS redirect, UTF-8, 404 page, security headers |
| Tests | `tests/check_site.py` | Automated checks on `dist/` (see T6) |

**Navigation:** one shared header with the main menu (6 links, current page has `aria-current="page"`)
and a language switcher. On small screens the menu collapses behind a button with `aria-expanded`.
Without JavaScript the menu is simply always visible.

**Language-switching mechanism:** each language is a separate folder with identical file names, so the
switcher link is always `../<other-lang>/<same-file>.html`. The visitor never loses their place. The
choice is stored in `localStorage` and used only by the root page to pick a language (see sequence
diagram). Each page declares `<html lang>`, `hreflang` alternates and `og:locale`.

**Storage approach:** no database and no server-side state. Content lives in version-controlled JSON
files; the only client-side storage is one `localStorage` key (`lang`) with no personal data.

## 4. UML models (editable sources)

- `docs/diagrams/use-case.puml` — use-case diagram (PlantUML)
- `docs/diagrams/sequence-language-switch.mmd` — sequence diagram of language switching (Mermaid)
- `docs/diagrams/components.mmd` — component diagram (Mermaid)

## 5. Design decisions and trade-offs

**DD-01 — Static pages generated from JSON instead of PHP or a JavaScript i18n library.**

- *Chosen because:* every language version is a real HTML page with its own URL, title and `lang`
  attribute (good for accessibility and search engines); works with JavaScript disabled; nothing to
  attack on the server; fast on the free host; content is separated from presentation (NFR-07).
- *Trade-off:* the site must be rebuilt (`python3 build.py`) after every content change, and 18 HTML
  files are uploaded instead of 6. Accepted because content changes rarely.
- *Alternative rejected:* client-side switching with JavaScript (one page, text swapped by JS). Simpler
  to upload, but search engines and screen readers would see only one language and the page would be
  empty without JavaScript.

**DD-02 — No contact form; a professional link (GitHub) instead.**

- *Chosen because:* InfinityFree's free plan blocks PHP `mail()`, and storing messages would mean
  storing visitors' personal data (NFR-04). It also removes spam and input-validation risks.
- *Trade-off:* visitors need a GitHub account or must use the profile's public contact options.

**DD-03 — No CSS framework and no web fonts.**

- *Chosen because:* keeps each page under 200 KB (NFR-06), no third-party requests (privacy), and full
  control over contrast and focus styles. System fonts include Kazakh Cyrillic letters.
- *Trade-off:* more hand-written CSS than with Bootstrap/Tailwind.

## 6. Visual design

After the prototype review (checkpoint #03) the visual identity was changed to **"lotus & sea"**: a calm, soft and
serious style chosen by the owner. Lotus pink and leaf green give softness and comfort; deep sea blue gives
seriousness and is used for all text, so readability is not affected.

| Token | Colour | Use | Contrast on page background |
|---|---|---|---|
| `--ink` | #16324a deep sea blue | headings, body text | 12.5 : 1 |
| `--ink-soft` | #4a5d70 muted sea | secondary text | 6.4 : 1 |
| `--accent` | #1f6170 sea teal | links, labels | 6.6 : 1 |
| `--lotus` | #d98ca0 lotus pink | decoration only (petals, timeline dots) | not used for text |
| `--leaf` | #7fa88c leaf green | decoration only (lily pads, tags) | not used for text |

Elements: original SVG lotus on calm water with lily pads (home page), lotus logo, petal markers before section
headings, a soft wave above the footer, gently floating lotus and drifting waves (switched off with
`prefers-reduced-motion`). Exact contrast values are computed by test T-15.

## 7. Reuse and licences

| Component | Source | Licence |
|---|---|---|
| All HTML/CSS/JS, `build.py` | Written for this project with AI assistance, reviewed by the owner | MIT (see `LICENSE`) |
| Lotus logo, favicon, lotus-on-water illustration, petal marker, footer wave | Original SVG drawn in code for this project | MIT |
| Fonts | Operating-system fonts (Segoe UI, Roboto, Georgia…) — not distributed | Licensed with the OS |
| Python standard library (`json`, `html`, `pathlib`) | python.org | PSF License |
| No photographs, icon packs or third-party libraries are used. | | |

## 8. Rendered diagrams

![Use-case diagram (PlantUML)](diagrams/png/use-case.png)

![Sequence diagram — language switching (Mermaid)](diagrams/png/sequence-language-switch.png)

![Component diagram (Mermaid)](diagrams/png/components.png)
