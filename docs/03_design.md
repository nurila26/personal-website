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
|  +--------+ +--------+ +--------+                 |  mountain + sun    |  |
|  | KBTU   | |3rd year| |   3    |                 |  illustration(SVG) |  |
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

The visual identity went through five versions, each after the owner's review:

| Version | Style | Owner's feedback |
|---|---|---|
| 1 | Light "paper": beige, navy, green, bar-chart illustration | Too strict, not personal |
| 2 | Light "lotus & sea": soft pink, green and blue | Not interesting enough |
| 3 | Dark "dusk over the lake": night sky, sunset pink | Shared a first moodboard; not her style yet |
| 4 | "Sakura editorial": blush pink, cherry blossoms | Shared a second moodboard; result too sweet |
| 5 (final) | **"Night mountain"**: serious Japanese-inspired editorial style in dark blue and grey | Based on the owner's third moodboard (dark Japanese web designs) |

The moodboards were used only as inspiration; **no image from them is used**. All graphics are original SVG
generated in code (night sky, snow-capped mountain, forest hills, red sun, logo).

| Token | Colour | Use | Contrast on background (#0d1520) |
|---|---|---|---|
| `--ink` | #ece6da washi cream | headings, body text | 14.8 : 1 |
| `--ink-soft` | #a7b3c2 slate grey | secondary text | 8.6 : 1 |
| `--accent` | #9cc3e6 sky blue | links, labels | 9.9 : 1 |
| `--steel` | #5b7a99 | section numbers, lines | decorative |
| `--sun` | #d0473b red | the only warm accent: sun, current-page dot, timeline dots | decorative |

Layout elements: full-width hero scene in which the owner's name is set in huge uppercase letters and a
snow-capped mountain rises in front of them; outlined pill call-to-action; vertical side label; numbered facts;
motto band between hairlines; numbered section headings (01, 02 …) with monospace labels; dark cards with thin
borders; monospace footer. Animations (drifting clouds, reveal on scroll) are disabled with
`prefers-reduced-motion`. Values computed by test T-15.

## 7. Reuse and licences

| Component | Source | Licence |
|---|---|---|
| All HTML/CSS/JS, `build.py` | Written for this project with AI assistance, reviewed by the owner | MIT (see `LICENSE`) |
| Logo and favicon (red sun over a mountain), night sky, snow-capped mountain and forest hills | Original SVG generated in code for this project | MIT |
| Fonts | Operating-system fonts (Segoe UI, Roboto, Georgia…) — not distributed | Licensed with the OS |
| Python standard library (`json`, `html`, `pathlib`) | python.org | PSF License |
| No photographs, icon packs or third-party libraries are used. | | |

## 8. Rendered diagrams

![Use-case diagram (PlantUML)](diagrams/png/use-case.png)

![Sequence diagram — language switching (Mermaid)](diagrams/png/sequence-language-switch.png)

![Component diagram (Mermaid)](diagrams/png/components.png)
