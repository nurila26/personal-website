# AGENTS.md — instructions for AI coding agents

## Scope
Personal website of Nurila Ongarova (KBTU, Information Systems, 3rd year). Static site, three
languages (kk, ru, en), hosted on InfinityFree. Requirements: `docs/01_requirements.md`.
Out of scope: authentication, databases, contact forms, analytics, trackers, CSS/JS frameworks.

## Repository map
- `content/*.json` — all text. **Never hard-code visible text in `build.py` or templates**, except the
  trilingual 404 heading.
- `build.py` — generator. Keep it dependency-free (Python standard library only).
- `src/assets/` — CSS/JS/SVG. `src/.htaccess` — server config.
- `tests/check_site.py` — automated checks; `docs/` — engineering evidence.

## Commands
- Build: `python3 build.py`
- Test: `python3 tests/check_site.py --browser` — must print `N/N checks passed` before any commit.
- Preview: `python3 -m http.server -d dist 8000`

## Conventions
- Every change to content must be made in **all three** JSON files with the same structure.
- Truthful content only. Do not invent achievements, projects, grades, dates or links.
  If information is missing, ask the owner — never insert placeholders into content.
- Never add phone numbers, addresses, grades, ID numbers, documents or private photos.
- Semantic HTML, one `<h1>` per page, `alt` for images, visible focus, contrast ≥ 4.5:1,
  respect `prefers-reduced-motion`.
- External links: `target="_blank" rel="noopener noreferrer"` plus a visually-hidden "opens in a new tab".
- No secrets in the repository (FTP passwords, tokens). Hosting credentials stay in the owner's head
  or password manager.
- Commit messages: `type: summary` (`feat`, `fix`, `docs`, `test`, `refactor`, `chore`), reference IDs
  such as FR-08, D-01 or R-03.

## Acceptance criteria
A change is done when: the build succeeds, all automated checks pass, AC-01…AC-10 in
`docs/01_requirements.md` still hold, and the owner has reviewed the text in all three languages.
