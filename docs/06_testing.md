# T6. Testing, security and quality

## 1. Requirements traceability

| Acceptance criterion | Requirement(s) | Test(s) | Result |
|---|---|---|---|
| AC-01 Education shows KBTU, major, year, school | FR-02, FR-10 | T-06, M-01 | Pass |
| AC-02 Switch EN → KK on same page, `lang="kk"` | FR-08 | T-05, T-16, M-02 | Pass |
| AC-03 Root URL opens remembered language | FR-09 | T-17, T-18 | Pass |
| AC-04 Portfolio shows subjects and projects, links work | FR-03, FR-04 | T-04, M-01 | Pass |
| AC-05 Mobile menu, 44 px targets, no horizontal scroll | NFR-01, NFR-02 | T-21, T-22, T-23, M-04 | Pass |
| AC-06 Skip link first, visible focus | NFR-03 | T-19, T-07, M-05 | Pass |
| AC-07 Images have alt / decorative hidden | NFR-03 | T-07 | Pass |
| AC-08 GitHub link works, no phone/address | FR-07, NFR-04 | T-08, M-01 | Pass |
| AC-09 404 page in three languages | FR-11 | T-20, M-06 | Pass |
| AC-10 Activities and plans in current language | FR-05, FR-06 | T-01, T-10, M-01 | Pass |
| — UTF-8 and Kazakh letters | NFR-08 | T-02, T-11, M-03 | Pass |
| — Contrast ≥ 4.5:1 (dark and light theme) | NFR-03 | T-15 | Pass |
| — Theme switch | FR-12 | T-27 | Pass |
| — Pond animation, reduced motion respected | FR-13, NFR-03 | T-28 | Pass |
| — Page weight < 600 KB | NFR-06 | T-12 | Pass |
| — HTTPS, headers, no secrets | NFR-05 | T-13, T-14, M-07 | Pass |
| — Content separated, build validates | NFR-07 | `build.py validate()` | Pass |

T-xx = automated (`tests/check_site.py`), M-xx = manual. The results of M-01…M-07 on the deployed site
and the user test are recorded in section 4 and in `08_launch.md`.

## 2. Automated tests (28 checks)

Run: `python3 build.py && python3 tests/check_site.py --browser`. Tools: Python, Playwright with Google Chrome
(desktop 1366×900, mobile 375×812 touch, 320×640, JavaScript disabled).

| ID | Area | Check |
|---|---|---|
| T-01 | Structure | All 18 language pages exist |
| T-02 | i18n | `<html lang>` matches folder; UTF-8 declared |
| T-03 | SEO / a11y | Unique titles, one `h1`, meta description, viewport |
| T-04 | Links | All internal links and `#anchors` resolve |
| T-05 | i18n | Switcher points to the same page in the other languages |
| T-06 | Navigation | Main navigation with all 6 pages on every page |
| T-07 | a11y / security | Skip link, `alt` on images, `rel="noopener"` on new-tab links |
| T-08 | Privacy | No phone numbers, 12-digit IDs or grades |
| T-09 | i18n quality | No words mixing Latin and Cyrillic letters |
| T-10 | Content | No placeholder text |
| T-11 | Encoding | Kazakh-specific letters present |
| T-12 | Performance | Every page (HTML + all files it loads) < 600 KB; the test was corrected to follow the actual references after photos were added |
| T-13 | Security | `.htaccess` forces HTTPS, UTF-8, 404 |
| T-14 | Security | No secrets in repository |
| T-15 | a11y | WCAG AA contrast of all text colour pairs |
| T-16 | i18n (browser) | AC-02 language switch keeps page |
| T-17 | i18n (browser) | AC-03 remembered language on root URL |
| T-18 | i18n (browser) | FR-09 browser-language detection |
| T-19 | a11y (browser) | Skip link receives first focus and is visible |
| T-20 | Error handling | 404 page has three language blocks with links |
| T-21 | Responsive | No horizontal scroll at 375 px on 18 pages |
| T-22 | Responsive / a11y | Mobile menu toggles, `aria-expanded`, tap targets ≥ 44 px |
| T-23 | Responsive | No horizontal scroll at 320 px on all 18 pages (extended after D-05) |
| T-24 | Dependability | Without JavaScript the navigation and content stay usable |
| T-25 | Quality | No JavaScript console errors on 18 pages |
| T-28 | Animation / a11y | Pond animation runs normally and is not started when `prefers-reduced-motion: reduce` (FR-13, NFR-03) |
| T-27 | Theme | Dark by default; theme button switches to light and the choice is kept on other pages; light palette also passes T-15 (FR-12) |
| T-26 | Responsive | Desktop header stays on one line in all languages at 1200 and 1366 px (added after D-04) |

**Run history:** run 1 — 23/25 (`docs/evidence/test-run-1.txt`); run 2 after fixes — 25/25
(`test-run-2.txt`); final run after review fixes — see `test-run-final.txt`.

## 3. Defects

| ID | Found by | Description | Severity | Fix | Commit |
|---|---|---|---|---|---|
| D-01 | T-09 | Kazakh card text "Өтken пәндер" mixed Latin and Cyrillic letters | Medium (visible typo, wrong for screen readers and search) | Retyped as "Өткен" | `f3b2312` |
| D-02 | T-14 | Secret scanner reported its own regular expression as a secret (false positive) | Low (test defect) | Scanner excludes its own file | `f3b2312` |
| D-07 | User test U-01 (another person, on a phone) | On the Education page the 3rd-year photo was cropped to a landscape frame from the centre, so the face was cut off | Medium | Photos cropped from the top (`object-position: 50% 22%`), square frame on phones; all four photos re-checked at 390 px | D-07 commit |
| D-06 | Owner's manual check of the deployed site (M-01) | After re-uploading, https://nurila.free.je showed the new HTML with the **old** stylesheet: browsers kept `style.css` from the first upload for 7 days because of the cache rule in `.htaccess` | High (site looked broken) | Asset URLs now carry a content hash (`style.css?v=…`, `main.js?v=…`), HTML is sent with `Cache-Control: no-cache` | cache-busting commit |
| D-05 | T-23 after sakura redesign | Decorative sun circle and long uppercase headings (e.g. "КОНФИДЕНЦИАЛЬНОСТИ") caused horizontal scroll at 320 px | Medium | Decoration hidden on small screens, headings may break/hyphenate, `overflow-x: clip` on `main`; T-23 extended to all 18 pages | `636e4fb` |
| D-04 | Visual review after dark redesign | Russian navigation wrapped onto two lines at 1366 px (label "Опыт и интересы" too long) | Low | Nav label shortened to "Опыт", menu collapses below 1100 px, regression test T-26 added | dark-theme commit |
| D-03 | Visual review of mobile screenshot | Language switcher stretched across the full width inside the open mobile menu | Low (cosmetic) | `.lang-switch { align-self: flex-start }` | `557072e` |

Further defects from the agentic review are listed in `07_ai_workflow.md`.

## 4. Manual tests and user testing

| ID | Test | Environment | Result |
|---|---|---|---|
| M-01 | Read every page in all three languages, check facts are correct | Deployed site, desktop | Pass |
| M-02 | Switch language on each page; never lose the page | Deployed site, phone | Pass |
| M-03 | Kazakh letters ә ғ қ ң ө ұ ү һ і display correctly | Deployed site, phone + desktop | Pass |
| M-04 | Mobile layout and menu on a real phone | Phone browser | Pass |
| M-05 | Keyboard only: Tab through Home page | Desktop browser | Pass |
| M-06 | Open a wrong URL → custom 404 | Deployed site | Pass |
| M-07 | `http://` redirects to `https://`, padlock shown | Deployed site | Pass |
| U-01 | User test with another person (result in `08_launch.md`; found D-07): tasks "find where Nurila studied", "switch to Kazakh on the Portfolio page", "find how to contact her" | Deployed site, tester's phone | see `08_launch.md` |

## 5. Security and dependability review

| Topic | Status |
|---|---|
| HTTPS | Free InfinityFree SSL; `.htaccess` redirects HTTP → HTTPS (301) |
| Input validation | The site accepts no user input (no forms, no query parameters used). Content is HTML-escaped at build time. |
| Secret handling | No credentials in code; FTP/hosting passwords not stored in the repository; test T-14 |
| Authentication | Not implemented (no private content) — no fake login page |
| Headers | `X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy`, `Permissions-Policy`, CSP (applied if host allows `mod_headers`) |
| External links | `rel="noopener noreferrer"` prevents reverse tabnabbing |
| Graceful failure | Works without JavaScript; `localStorage` access wrapped in `try/catch`; custom 404 |
| Backup | Full source in Git (GitHub) + release archive `release-v1.0.zip`; site can be rebuilt with one command |
