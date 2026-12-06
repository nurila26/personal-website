# T7. Repository, AI workflow and agentic code review

## 1. Repository

Git repository with meaningful commits (`git log --oneline`), `README.md`, `AGENTS.md`, `LICENSE`, diagram sources
in `docs/diagrams/`. Commits follow the order of the engineering process:

| Commit | Message (summary) | Stage |
|---|---|---|
| `71e843c` | requirements baseline, user stories and backlog (T1) | Requirements |
| `97e1b69` | sitemap, wireframes, architecture and UML sources (T3) | Design |
| `6bacc4c` | iteration 1 — static generator, trilingual content, responsive layout | Implementation |
| `2279b83` | automated static and browser checks (25 checks) | Testing |
| `f3b2312` | fix D-01, D-02 | Debugging |
| … | README, AGENTS.md, licence, T2, T4, T5 docs | Documentation |
| `6a2056d` | apply agentic review findings (iteration 2) | Review / refactoring |
| `f3a7ead` | redesign "lotus & sea" and professional rewrite of texts | Checkpoint #03 feedback |
| `636e4fb` | "sakura editorial" theme | Owner's design review |
| `fab80ac` | final "night mountain" theme | Owner's design review |
| tag `v1.0` | release | Launch |

## 2. AI workflow and context engineering

Tool: **Claude (Anthropic), model Claude Opus 5.5**, via claude.ai, 2026-12-06. The full prompts and responses
of the meaningful exchanges are in `03_AI_Evidence.pdf`. Summary:

| # | Purpose | Prompt summary | Output used | Problems found | Verification |
|---|---|---|---|---|---|
| E-1 | Planning | Read the TSIS PDF, explain what is required | Summary of 8 tasks, deliverables, deadline | — | Compared with the PDF |
| E-2 | Requirements | Personal data: name, major, school, subjects, goal, GitHub | Requirements, user stories, first site version | AI asked for missing facts instead of inventing them | Owner checked every fact |
| E-3 | Implementation | Hobbies, achievements ("none"), Juz40 work, school city, PP1/PP2 languages, e-mail | Complete content in three languages | "Achievements: none" → honest "Milestones" | Owner reviewed texts |
| E-4 | Testing | Write automated checks for requirements | 25 checks in `tests/check_site.py` | First run 23/25 | Test output saved |
| E-5 | Debugging | Fix the failing checks | D-01 Kazakh typo, D-02 scanner false positive | — | Re-run 25/25 |
| E-6 | Agentic review | Independent agent reviews code against requirements, security, a11y, maintainability | 12 findings | 1 rejected, 3 corrected | Each finding checked in code / test |
| E-7 | Refactoring | Apply accepted findings | Commit `6a2056d` | — | Re-run 25/25 |
| E-9 | Content + design | RUP photo, StudySync details, moodboard → darker | Full course list, StudySync, dark theme | D-04 menu wrap → T-26 | 26/26 |
| E-11 | Final design | Too sweet → dark blue/grey Japanese style | "Night mountain" theme (`fab80ac`) | — | 26/26 |
| E-10 | Design | Second moodboard → sakura style | Theme "sakura editorial" (`636e4fb`) | D-05 overflow at 320 px → T-23 extended | 26/26 |
| E-8 | Owner review | Design and text not to my taste; Kazakh unnatural | Redesign "lotus & sea", professional texts (`f3a7ead`) | All 3 languages kept (requirement) | Re-run 25/25, own reading |

**Context engineering.** Instead of a vague prompt ("make me a website"), the assistant always had:
the complete assignment PDF (requirements + definition of done); the owner's real data; explicit constraints
(truthful content only, InfinityFree free plan, no purchases, three languages); the repository map and conventions
in `AGENTS.md`; and requirement IDs in `docs/01_requirements.md`. The review agent was given the requirement
file, the design file, the list of source files, the hosting constraints and the review criteria.

## 3. Agentic code review

A separate AI agent (fresh context, had not seen the work being produced) reviewed the repository read-only.
Prompt (exact):

> You are a code reviewer. Review the static personal-website project at /home/claude/nurila-site (do NOT modify any
> files; read-only review). […] Review the code against: (1) the requirements, (2) security (HTTPS, headers, CSP,
> XSS via content, link safety, secrets), (3) accessibility (WCAG 2.1 AA basics […]), (4) maintainability […],
> (5) translation quality of Kazakh and Russian text if you can judge it. Return a numbered list of concrete
> findings, at most 12, most important first. […] Only report things you verified […].

(Full prompt and full response: `03_AI_Evidence.pdf`, exchange 6.)

### Accepted suggestions

| ID | Finding | My verification | Change |
|---|---|---|---|
| R-01 | Privacy statement says "no cookies", but InfinityFree's anti-bot system sets a `__test` cookie on every visit | Read InfinityFree's official forum article on its browser security system: the check sets a `__test` cookie on free hosting accounts | Privacy text in all three languages now says the site sets no cookies but the host adds a technical `__test` cookie |
| R-02 | Content marked `.reveal` stays invisible if `main.js` fails, because the `js` class was set by a separate inline script | Blocked `main.js` in Chrome on the old version: `h1` and card opacity = 0 (invisible). After fix: opacity = 1 (`docs/evidence/review-verification.txt`) | `main.js` sets the `js` class itself; reveal uses a `reveal-on` class added only when the observer starts; `h1` and lead are never hidden |
| R-04 | Language links were 38 px high (< 44 px, AC-05); test T-22 measured only the main menu | Measured in Chrome at 375 px: heights 38, 38, 38 px | `min-height: 44px`; T-22 now measures all links in `#site-nav` |
| R-06 | Links from JSON were escaped but the scheme was not checked (`javascript:` would pass) | Read `build.py` | `validate()` allows only `https://`, `mailto:` and local `.html` links; checks section ids and layouts |
| R-09 | Mixed-language text on 404/root pages without `lang` (WCAG 3.1.2) | Read output HTML | Each part wrapped in `<span lang="…">` |
| R-10, R-11 | "Активности" is a calque in Russian; "Аудиториядан тыс" unnatural in Kazakh; inconsistent "KK · RU" labels | Compared with the wording used elsewhere on the site; final wording approved by the owner | Russian nav "Вне учёбы", Kazakh h1 "Сабақтан тыс өмірім", labels "ҚАЗ · РУС · ENG" |
| R-12 | Wrong contrast numbers in CSS comments; language links named only "ҚАЗ/РУС/ENG" for screen readers | Compared with T-15 output | Comments corrected; `aria-label="ҚАЗ — Қазақша"` etc. |

### Corrected suggestions (accepted with changes)

| ID | Agent's suggestion | What I did instead and why |
|---|---|---|
| R-03 | Remove `'unsafe-inline'` from CSP using a SHA-256 hash for the inline script; add `object-src 'none'`; **add HSTS** | Removed **all** inline scripts (root redirect moved to `assets/root.js`; class switch moved into `main.js`, loaded in `<head>`), so no hash is needed; added `object-src 'none'`. **HSTS not enabled:** the HTTPS certificate of a free subdomain is a system-wide certificate controlled by InfinityFree, not by me; if it ever fails or lapses, HSTS would make the site completely unreachable for returning visitors for a year. Risk documented instead. |
| R-05 | Make the build fail while `SITE_URL` is a placeholder | Added `hreflang="x-default"` and `og:url`; `SITE_URL` can be set by environment variable and is set to the real subdomain for the release build. Failing the build would block local development, which needs no public URL. |
| R-08 | "Source code on GitHub" points to the profile, not a repository; also check e-mail spelling | Label changed to "My GitHub profile" until the repository is public, then the link points to the repository. E-mail spelling `n_onggarova@kbtu.kz` is exactly as given by the owner. |

### Rejected suggestion

| ID | Agent's suggestion | Reason for rejecting |
|---|---|---|
| R-07 | Discover languages automatically from `content/*.json` and compare files recursively | The explicit `LANGS` list defines the order of the switcher and prevents a half-finished draft file (e.g. `tr.json`) from being published by accident. `validate()` already stops the build on missing pages, sections, UI strings or placeholders, which covers the real risk. With three fixed languages the extra code adds complexity without benefit. The README documents the one extra step (add the code to `LANGS`). |
