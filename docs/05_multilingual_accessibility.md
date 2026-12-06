# T5. Multilingual and accessible experience

## 1. Coverage

All essential content exists in **Kazakh (kk), Russian (ru) and English (en)**: 6 pages × 3 languages = 18 pages,
plus a trilingual 404 page and a trilingual language-choice fallback on the root page.

| Element | KK | RU | EN | Where |
|---|---|---|---|---|
| Page content (headings, text, cards, tags) | ✔ | ✔ | ✔ | `content/*.json → pages` |
| Navigation labels | ✔ | ✔ | ✔ | `pages.*.nav` |
| Buttons / links ("Menu", "Open", "Write an e-mail") | ✔ | ✔ | ✔ | `ui`, item links |
| Screen-reader texts (skip link, "opens in a new tab", nav labels) | ✔ | ✔ | ✔ | `ui` |
| Page metadata (`<title>`, meta description, `og:locale`) | ✔ | ✔ | ✔ | `pages.*.title / description` |
| Error message (404) | ✔ | ✔ | ✔ | `error404` |
| Validation messages | n/a | n/a | n/a | The site has no forms (design decision DD-02) |

The build script **refuses to build** if any language misses a page, a section, a UI string, or contains `TODO`
(`build.py → validate()`), so an incomplete translation cannot be deployed.

## 2. Switching languages

- A switcher **ҚАЗ | РУС | ENG** is in the header of every page (also inside the mobile menu).
- It opens the **same page** in the other language (`/en/education.html → /kk/education.html`), so the visitor
  never loses their place (AC-02, test T-16).
- The current language is marked with `aria-current="true"`; each link has `lang` and `hreflang` so screen
  readers pronounce "Қазақша/Русский" correctly.
- The choice is remembered (`localStorage`), and the root URL opens the remembered language → browser
  language → Kazakh (AC-03, FR-09, tests T-17, T-18).

## 3. Language declaration and encoding

- `<html lang="kk|ru|en">` on every page (T-02); `<meta charset="utf-8">` first in `<head>`.
- `.htaccess` sends `AddDefaultCharset UTF-8`.
- Automated check T-11 confirms Kazakh letters ә ғ қ ң ө ұ ү і are present in the built files; manual test M-03
  checks they display correctly on the deployed site.

## 4. Translation review and terminology

Machine translation (AI) produced the first drafts; the owner reviewed each language. Consistent glossary:

| English | Russian | Kazakh |
|---|---|---|
| Information Systems | Информационные системы | Ақпараттық жүйелер |
| Kazakh-British Technical University (KBTU) | Казахстанско-Британский технический университет (КБТУ) | Қазақстан-Британ техникалық университеті (ҚБТУ) |
| Home / Education / Portfolio / Activities / Plans / Contact | Главная / Образование / Портфолио / Активности / Планы / Контакты | Басты бет / Білім / Портфолио / Белсенділік / Жоспарлар / Байланыс |
| Programming Principles | Принципы программирования | Бағдарламалау негіздері |
| Algorithms and Data Structures | Алгоритмы и структуры данных | Алгоритмдер және деректер құрылымдары |
| Analyst (systems / business) | Аналитик (системный / бизнес) | Талдаушы (жүйелік / бизнес) |
| UNT | ЕНТ | ҰБТ |

Defect found in review: **D-01** — the Kazakh word "Өткен" was typed as "Өтken" (Latin letters inside a Cyrillic
word). Detected by automated check T-09 and fixed in commit `f3b2312`.

## 5. Accessibility measures

| Measure | Implementation |
|---|---|
| Skip link | "Skip to content" is the first focusable element (T-19) |
| Landmarks | `header`, two labelled `nav` (main, language), `main`, `footer` |
| Headings | Exactly one `h1` per page, sections use `h2`, cards `h3` (T-03) |
| Current page | `aria-current="page"` in main navigation |
| Mobile menu | Real `<button>` with `aria-expanded` and `aria-controls`; closes with Esc; 44 px tap targets (T-22) |
| Focus | 3 px visible outline on every interactive element (`:focus-visible`) |
| Contrast | All text colour pairs ≥ 4.5:1 (T-15: 5.2 – 14.7) |
| Images | Decorative SVG chart is `aria-hidden`; no informative images without text |
| Motion | Animations are disabled with `prefers-reduced-motion: reduce` |
| No-JS | Without JavaScript all navigation and content remain available (T-24) |
