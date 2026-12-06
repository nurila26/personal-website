# T4. Vibe-coded implementation

## 1. Tool

- **AI coding assistant:** Claude (Anthropic), model **Claude Opus 5.5**, used through claude.ai. The assistant had a sandboxed Linux workspace where it
  could write files, run Python, Git and a headless Chrome browser.
- **Date:** 2026-12-06.

## 2. Exact initial prompt

The workflow started with the assignment PDF and two prompts. They are reproduced exactly (original language:
Russian), with an English translation.

**Prompt 1 (planning)** — attachment: `Lesson_14_-_Software_Engineering_-_TSIS_01.pdf`
> Это файл с требованиями по TSIS дисциплина Software engineering прочитай весь файл и скажи что тут просят.Дальше мы вместе сделаем этот ТСИС
>
> *EN: This is the requirements file for TSIS in Software Engineering. Read the whole file and tell me what is required. Then we will do this TSIS together.*

**Prompt 2 (requirements input → first version)** — answer to the assistant's questions about content:
> 1. Имя и фамилия. Специальность и курс в КБТУ: Онгарова Нурила,информационные системы 3 курс
> 2. Какую школу вы окончили.99 средняя школа
> 3. Какие предметы вы уже прошли. Ваши хобби, достижения, внеучебные активности, проекты, планы на будущее.Я прошла АДС,ПП1-2,Web development,Databases,Comp networks.На будущее я планирую быть аналитиком
> 4. Какие контакты можно указать (например, университетская почта, GitHub, LinkedIn).nurila26 гитхаб
> 5. Есть ли уже аккаунты на GitHub и InfinityFree. да есть гитхаб акк

**Prompt 3 (missing details)** — answer to follow-up questions (hobbies, achievements, school city, analyst type,
languages of PP1/PP2, e-mail). Full text in `03_AI_Evidence.pdf`, exchange 3.

Context given to the assistant (context engineering): the complete assignment PDF (all requirements and the
definition of done), the owner's real data, the constraint "do not invent facts", the hosting constraint
(InfinityFree free plan), and later the repository map in `AGENTS.md` and the requirements in
`docs/01_requirements.md`.

## 3. First usable output

Commit **`6bacc4c`** — *"feat: iteration 1 — static generator, trilingual content, responsive layout"*.
It contained `build.py`, `content/{kk,ru,en}.json`, `src/assets/style.css`, `main.js`, `favicon.svg` and
`.htaccess`. It built 18 pages + 404 + root page; screenshots are in `docs/evidence/`.

## 4. Implementation summary

| Concern | Implementation |
|---|---|
| Semantic HTML | `header`, `nav` ×2 (labelled), `main`, `section` with `aria-labelledby`, `footer`; lists for cards |
| Maintainable CSS | One stylesheet, CSS custom properties for colours and fonts, mobile-first media queries, no framework |
| JavaScript | ~60 lines, progressive enhancement only (menu, language memory, reveal animation) |
| Content vs presentation | All text in `content/*.json`; `build.py` contains only structure; CSS only presentation |
| Validation | `validate()` fails the build on missing translations, pages, sections or placeholder text |
| Escaping | All content passes through `html.escape()` before insertion (prevents HTML injection from content) |

## 5. Inspection of generated code (clean-up)

| Check | Result |
|---|---|
| Unused code / files | Removed a duplicated test check (T-20 was registered twice and then popped) — replaced by one clear check |
| Placeholder text | AI draft contained `TODO` markers where facts were unknown; build refuses `TODO`; all replaced with the owner's real answers (none invented) |
| Fabricated claims | Assistant asked the owner instead of inventing hobbies, achievements or projects; "Achievements" became "Milestones" because there are no awards yet |
| Exposed secrets | None; automated check T-14 scans the repository |
| Dependencies | Website: none. Build: Python standard library only. Tests: Playwright (dev only, not deployed) |
