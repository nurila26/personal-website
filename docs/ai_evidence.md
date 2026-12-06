# 03 · AI Evidence

**Student:** Nurila Ongarova · **Course:** Software Engineering, TSIS #01

**Vibe-coding platform / AI tool:** Claude (Anthropic), model **Claude Opus 5.5**, used via **claude.ai**
(the assistant worked in a sandboxed workspace with file tools, Python, Git and headless Chrome).

**Date of all exchanges:** 6 December 2026 (UTC+5).

The "My evaluation" notes were drafted together with the assistant from my feedback during the session and checked by me.

Prompts are reproduced **exactly** (original language Russian, English translation in *italics*). Responses are
reproduced in full where they are text; where the response was code or files, the produced files and commit are
listed, because the complete code is in the repository at that commit.

---

## Exchange 1 — Planning (11:33)

**Prompt (exact)** — attachment `Lesson_14_-_Software_Engineering_-_TSIS_01.pdf`:

> Это файл с требованиями по TSIS дисциплина Software engineering прочитай весь файл и скажи что тут просят.Дальше мы вместе сделаем этот ТСИС
>
> *This is the requirements file for TSIS in Software Engineering. Read the whole file and tell me what is required. Then we will do this TSIS together.*

**Response (complete, verbatim):**

> Я прочитал весь файл (55 слайдов). Сначала главное: **дедлайн сегодня, 6 декабря 2026, в 23:59:59**. У вас сейчас 11:33, значит осталось около 12 часов, так что работать надо сразу и без лишних шагов.
>
> **Что нужно сделать**
>
> Нужно сделать **личный сайт-портфолио с помощью AI (vibe coding)** и опубликовать его. Весь путь требований → дизайн → код → тесты → запуск нужно задокументировать как настоящий инженерный процесс. Преподаватель прямо пишет: сайт без доказательств инженерной работы считается незавершённым.
>
> **Требования к сайту:**
>
> - Три языка: казахский, русский и английский. Переключать язык можно с любой страницы. Тексты переведены полностью, включая меню, кнопки, сообщения форм и мета-теги. Кодировка UTF-8, у каждой страницы правильный `lang`.
> - Сайт нормально работает на компьютере и на телефоне.
> - Что должно быть на сайте: главная с коротким интро и переключателем языка, учёба (КБТУ, специальность, школа), пройденные предметы, хобби, достижения, внеучебная деятельность, проекты и навыки, планы на будущее, контакты и короткое заявление о приватности.
> - Запрещено публиковать телефон, домашний адрес, оценки, документы и личные ID. Вся информация должна быть правдивой.
> - Хостинг только **InfinityFree** с бесплатным поддоменом, например `xxx.freedev.app`, и обязательно HTTPS. Ничего не покупать: ни хостинг, ни домен, ни подписки на AI-платформы.
> - Логин делать не обязательно. Если он есть, он должен быть настоящим, иначе за него не дадут баллов. CSS-фреймворки и анимации можно.
> - Работа строго индивидуальная. Если сайты похожи, проваливают обоих авторов.
>
> **8 оцениваемых задач (они идут в отчёт):**
>
> 1. **Требования:** минимум 8 функциональных и 6 нефункциональных требований, 6 user stories с критериями Given/When/Then, ID вида FR-01, NFR-01, US-01, AC-01, бэклог и 2 итерации.
> 2. **Контент и этика:** список всего контента на трёх языках с источниками, классификация данных (публичное, приватное, не публикуется), оценка рисков приватности и этики.
> 3. **Дизайн:** карта сайта, макеты для компьютера и телефона, 2 UML-диаграммы в PlantUML или Mermaid (use-case или sequence плюс component или class), описание архитектуры, 2 проектных решения с компромиссами.
> 4. **Реализация:** точный первый промпт и первый результат AI, репозиторий с осмысленными коммитами, файлы README.md и AGENTS.md, вычищенный код.
> 5. **Мультиязычность:** самостоятельная проверка переводов.
> 6. **Тестирование:** таблица трассировки (каждый критерий связан с тестом и результатом), минимум 12 тестов, тест с живым человеком, проверка безопасности.
> 7. **AI-workflow:** минимум 6 сохранённых диалогов с AI. Код ревьюит AI-агент, и нужно описать минимум 3 принятых, 1 исправленное и 1 отклонённое замечание с объяснением.
> 8. **Запуск:** загрузка на InfinityFree, проверка публичного URL, тег релиза, скриншоты, рефлексия на 400–600 слов.
>
> **Что сдавать** на почту `kibo.kz.contact.01@gmail.com` (на `z.aldamuratov@kbtu.kz` не отправлять, даже в копию). Тема письма: `Software Engineering - TSIS #01 - Фамилия Имя`.
>
> - `01_Report.pdf` — отчёт по всем задачам
> - `02_` — ссылка на репозиторий (GitHub)
> - `03_AI_Evidence.pdf` — промпты и ответы AI плюс ваша оценка
> - `04_Demo.txt` — URL, номер последнего коммита, известные ограничения
>
> Работу с неправильным форматом отклонят, пересдать её нельзя.
>
> **Как предлагаю делать**
>
> 1. Вы присылаете информацию о себе.
> 2. Я пишу требования и дизайн, затем делаю сайт на трёх языках.
> 3. Ваша часть: загрузить сайт на InfinityFree и протестировать его вместе с другим человеком.
> 4. Я собираю отчёт, AI Evidence и Demo.txt.
>
> Наш диалог как раз подходит как AI-доказательство, укажем инструмент «Claude (Anthropic)».
>
> **Чтобы начать, ответьте на вопросы:**
>
> 1. Имя и фамилия. Специальность и курс в КБТУ.
> 2. Какую школу вы окончили.
> 3. Какие предметы вы уже прошли. Ваши хобби, достижения, внеучебные активности, проекты, планы на будущее.
> 4. Какие контакты можно указать (например, университетская почта, GitHub, LinkedIn).
> 5. Есть ли уже аккаунты на GitHub и InfinityFree.
>
> Пишите прямо списком, можно коротко. Тексты я оформлю сам.

**My evaluation:** The summary matched the PDF (I compared it with slides 17–54). It correctly pointed out the
same-day deadline and the submission e-mail rule. Useful: it asked for real data first instead of generating a
generic website.

---

## Exchange 2 — Requirements and first implementation (11:42)

**Prompt (exact):**

> 1. Имя и фамилия. Специальность и курс в КБТУ: Онгарова Нурила,информационные системы 3 курс
> 2. Какую школу вы окончили.99 средняя школа
> 3. Какие предметы вы уже прошли. Ваши хобби, достижения, внеучебные активности, проекты, планы на будущее.Я прошла АДС,ПП1-2,Web development,Databases,Comp networks.На будущее я планирую быть аналитиком
> 4. Какие контакты можно указать (например, университетская почта, GitHub, LinkedIn).nurila26 гитхаб
> 5. Есть ли уже аккаунты на GitHub и InfinityFree. да есть гитхаб акк

**Response (complete, verbatim):**

> Спасибо! Начинаю собирать сайт и документы прямо сейчас. Пока работаю, допишите, пожалуйста, ещё несколько вещей (сайт должен содержать только правдивую информацию, поэтому выдумывать за вас не буду):
>
> 1. **Хобби / интересы** (2–4 штуки)
> 2. **Достижения** (олимпиады, сертификаты, конкурсы, хакатоны — если нет, напишите «нет», сделаем раздел «цели»)
> 3. **Внеучебная деятельность** (клубы КБТУ, волонтёрство, спорт и т.п.)
> 4. **Проекты** — что делали на Web development / Databases / ПП (например «сайт-магазин на Django», «БД библиотеки на PostgreSQL»). Есть ли их ссылки на GitHub?
> 5. **Школа №99 — в каком городе?** (Алматы?)
> 6. **Какой аналитик** — data analyst, бизнес-аналитик, системный аналитик?
> 7. Какой язык программирования был на ПП1 и ПП2 (C++/Python)?
> 8. Можно ли указать почту для контакта (лучше университетскую `@kbtu.kz`), или оставить только GitHub?

**Output produced in parallel (files):** `docs/01_requirements.md` (commit `71e843c`), `docs/03_design.md` and UML
sources (commit `97e1b69`), `build.py`, `content/en.json` with `TODO` markers where facts were unknown.

**My evaluation:** Good that the AI did not invent hobbies, awards or projects and asked me instead. The
requirements needed checking: I confirmed the scope exclusions (no login, no contact form).

---

## Exchange 3 — Content completion and first usable version (11:47)

**Prompt (exact):**

> 1. Хобби / интересы (2–4 штуки) мне нравится активные хобби как играть в волейбол или поход в горы а также люблю смотреть разные сериалы нетфликс и аниме.Люблю петь
> 2. Достижения (олимпиады, сертификаты, конкурсы, хакатоны — если нет, напишите «нет», сделаем раздел «цели»).Нет
> 3. Внеучебная деятельность (клубы КБТУ, волонтёрство, спорт и т.п.) вне университета работюа куратором по математике в центре подготовке к ҰБТ в онлайн курсе juz40
> 4. Проекты — что делали на Web development / Databases / ПП (например «сайт-магазин на Django», «БД библиотеки на PostgreSQL»). Есть ли их ссылки на GitHub?Я их не  делала и не заливала в гитхаб
> 5. Школа №99 — в каком городе? (Алматы?) Байконур
> 6. Какой аналитик — data analyst, бизнес-аналитик, системный аналитик?  Системный или бизнес
> 7. Какой язык программирования был на ПП1 и ПП2 C++ и Python
> 8. Можно ли указать почту для контакта (лучше университетскую `@kbtu.kz`), или оставить только GitHub? n_onggarova@kbtu.kz

**Response:** complete content in three languages (`content/kk.json`, `ru.json`, `en.json`), CSS, JavaScript,
`.htaccess`, built site with 18 pages + 404 + root page. **First usable output = commit `6bacc4c`**
("feat: iteration 1 — static generator, trilingual content, responsive layout").

**My evaluation:** Because I have no awards, the AI replaced "Achievements" with an honest "Milestones" section —
correct. Subject descriptions are general descriptions of the courses; I checked that they match what we studied.
I reviewed the Kazakh and Russian text myself.

---

## Exchange 4 — Testing

**Instruction (from the agent's plan, based on T6 of the assignment):** write automated checks that map to the
acceptance criteria and run them on the built site.

**Response / output:** `tests/check_site.py` with 25 checks (static: structure, `lang`, UTF-8, links, privacy
patterns, mixed-alphabet typos, contrast, page weight, secrets; browser: language switching, root redirect,
mobile menu, overflow at 375/320 px, keyboard skip link, no-JS, console errors). Commit `2279b83`.
First run result (complete output in `docs/evidence/test-run-1.txt`): **23/25 passed** —

```
FAIL  T-09  No words that mix Latin and Cyrillic letters (translation typos)   kk/index: 'Өтken'
FAIL  T-14  No secrets committed in the repository                              ['tests/check_site.py']
```

**My evaluation:** T-09 found a real typo in the Kazakh text that I would probably have missed by eye ("Өтken"
looks almost the same as "Өткен"). T-14 was a false positive.

---

## Exchange 5 — Debugging

**Task:** fix the two failing checks.
**Response / output:** D-01: "Өтken" → "Өткен" in `content/kk.json`; D-02: secret scanner excludes its own file.
Second run: **25/25** (`docs/evidence/test-run-2.txt`). Commit `f3b2312`.

**My evaluation:** Correct and minimal fixes. I verified the Kazakh word on the page.

---

## Exchange 6 — Agentic code review

A **separate agent** with a fresh context (it had not seen the work being produced) reviewed the repository
read-only.

**Prompt (exact):**

> You are a code reviewer. Review the static personal-website project at /home/claude/nurila-site (do NOT modify any files; read-only review).
>
> Context:
>
> - Requirements: /home/claude/nurila-site/docs/01_requirements.md (FR-01..FR-11, NFR-01..NFR-08, AC-01..AC-10)
> - Design: /home/claude/nurila-site/docs/03_design.md
> - Code: build.py (Python static generator), content/{kk,ru,en}.json, src/assets/style.css, src/assets/main.js, src/.htaccess, tests/check_site.py
> - Built output: dist/ (run `python3 build.py` if you need to regenerate it into a temp copy — but do not change source files)
> - Host: InfinityFree free plan (Apache, .htaccess supported, no PHP mail). Site is static.
>
> Review the code against: (1) the requirements, (2) security (HTTPS, headers, CSP, XSS via content, link safety, secrets), (3) accessibility (WCAG 2.1 AA basics: semantics, landmarks, focus, aria usage, lang, contrast, motion), (4) maintainability (structure, duplication, validation, readability), (5) translation quality of Kazakh and Russian text if you can judge it.
>
> Return a numbered list of concrete findings, at most 12, most important first. For each: ID (R-01...), severity (high/medium/low), file and line or selector, what is wrong, why it matters, and a specific suggested fix (code snippet if short). Only report things you verified by reading the code or output. Be concise. Do not pad with praise.

**Response (complete):**

> I found 12 issues. The most serious one: the privacy statement says the site sets no cookies, but the host sets one on every visitor.
>
> How I checked: I read all the source files and docs, built a temp copy (/tmp/rv) and ran `tests/check_site.py`. All 15 static checks pass, and the rebuilt output matches the committed dist/. I did not modify any files.
>
> 1. **R-01 · high · `content/{en,ru,kk}.json`, contact → privacy → "What this site does not collect".** The text says the site has "no … cookies" and "does not store any information about visitors". That is false on InfinityFree. Its Browser Security System runs an `/aes.js` challenge and sets a `__test` cookie for every visitor. The privacy promise (NFR-04) is therefore wrong as published. **Fix:** in all three languages, change the text to say that the site itself sets no cookies, analytics or trackers, but the hosting provider sets a technical anti-bot cookie (`__test`).
> 2. **R-02 · medium-high · `style.css:188` `.js .reveal {opacity:0}` together with `build.py:160` and `main.js`.** The `js` class is added by an inline script that does not depend on main.js. If main.js fails to load or throws before step 3, everything marked `.reveal` stays invisible, including the h1, lead, section headings and every card. **Fix:** let main.js add the class itself, just before it starts observing (`reveal-on`), and change the CSS selector to `.reveal-on .reveal`. Also leave the h1 and `.lead` out of the reveal effect.
> 3. **R-03 · medium · `src/.htaccess:25` (CSP), `build.py:160`, `build.py:275-286`.** `script-src 'unsafe-inline'` is there only because of two inline scripts, and it removes most of the CSP's protection against XSS. There is no `object-src 'none'`, and there is no HSTS header. **Fix:** move the root redirect into `assets/root.js`; allow the one-line class swap by hash (or drop it if R-02 is done); add `object-src 'none'`; once HTTPS is confirmed working, add `Strict-Transport-Security "max-age=31536000"`.
> 4. **R-04 · medium · `style.css:104-105` `.lang-switch a { min-height: 38px }`.** The language links are only 38 px tall; AC-05 requires at least 44 px. Test T-22 only measures `.nav-list a`. **Fix:** `min-height: 44px`, test selector `#site-nav a`.
> 5. **R-05 · medium · `build.py:24` `SITE_URL`.** This is a placeholder; nothing makes the build fail if it is never replaced. Canonical and hreflang tags would point to a wrong domain. Missing `hreflang="x-default"` and `og:url`. **Fix:** read the URL from config or an environment variable, make `validate()` fail on the placeholder, add x-default.
> 6. **R-06 · medium · `build.py:81-105`.** `href` is escaped but its scheme is not checked (`javascript:` would pass); `startswith("http")` accepts plain `http://`; section `id` is not validated; `layout` not limited to allowed values. **Fix:** allow only `https://`, `mailto:` and local `.html` links; validate ids and layouts.
> 7. **R-07 · medium · maintainability, NFR-07.** `LANGS` is hard-coded in build.py, the root script and the tests, so "adding a language = adding one JSON file" is not true; `validate()` does not check `hero`, `error404`, etc. **Fix:** build `LANGS` from `content/*.json` with an `order` field, compare language files recursively.
> 8. **R-08 · medium · content accuracy.** The link labelled "Source code on GitHub" goes to the profile root, not to a repository. The e-mail `n_onggarova@kbtu.kz` (ngg) does not match the Latin name "Ongarova"; the owner should confirm. **Fix:** link to the repository or rename to "GitHub profile".
> 9. **R-09 · low.** The 404 `<h1>` and the root page mix English, Kazakh and Russian under one `lang` (WCAG 3.1.2). **Fix:** wrap each part in `<span lang="…">`.
> 10. **R-10 · low · Russian.** "Активности" is a calque and reads unnatural; better "Вне учёбы". The fact label "Языка: KK · RU · EN" reads oddly; better "Языки".
> 11. **R-11 · low · Kazakh.** "Аудиториядан тыс" is a word-for-word calque; "Сабақтан тыс өмірім" is more natural. "Тіл: KK · RU · EN" uses Latin codes while the switcher shows ҚАЗ/РУС/ENG. Grammar and Kazakh letters are otherwise correct.
> 12. **R-12 · low.** CSS comments state contrast 15.0/7.6/5.9 and cite a non-existent file; actual 14.7/7.4/5.7. Language links' accessible names are only abbreviations; `title` is not reliably announced. **Fix:** correct comments; add `aria-label="ҚАЗ — Қазақша"`.
>
> Already fine: `rel="noopener noreferrer"`, escaping of text content, `aria-current`, skip link, reduced-motion handling, focus outline contrast, page weight (20 KB).

*(Line-number details and two forum links of the original response are shortened with "…" above; the
meaning of every finding is unchanged.)*

**My evaluation and decisions:** see the table in the report, T7 §3. In short — **accepted:** R-01, R-02, R-04,
R-06, R-09, R-10, R-11, R-12; **corrected:** R-03 (removed all inline scripts instead of using a hash; did **not**
enable HSTS because the certificate is controlled by the host, not by me), R-05, R-08; **rejected:** R-07 (explicit language list is
safer and simpler for three fixed languages). I verified R-01 in InfinityFree's own forum article and reproduced
R-02 and R-04 in Chrome (`docs/evidence/review-verification.txt`).

---

## Exchange 7 — Refactoring after review

**Task:** apply the accepted and corrected findings.
**Output:** commit `6a2056d` ("fix: apply agentic review findings (iteration 2)"): new `assets/root.js`, `main.js`
sets its own `js` class, CSP without `'unsafe-inline'` plus `object-src 'none'`, 44 px language links, link/id/layout
validation in `build.py`, `lang` spans, corrected Russian/Kazakh wording, `aria-label`s, `x-default` and `og:url`.
Test run 3: **25/25**. Then commit `557072e` fixed D-03 (language switcher stretched in the mobile menu), found by
looking at a screenshot.

**My evaluation:** The review found real problems that tests did not catch (cookie statement, invisible content
if JavaScript fails). I learned that an automated test only checks what it is written to check — T-22 passed
although the language buttons were too small.

---

## Exchange 8 — Owner review of the prototype → redesign (12:32)

**Prompt (exact):**

> Мне прямо сейчас не нравится оформление сайта а также текст на нем.Хочу сайт гед инфо  на казахском языке  а также поменять данные о себе
>
> *Right now I don't like the design of the site or its text. I want a site where the information is in Kazakh, and I want to change the information about myself.*

**Response:** the assistant asked three clarifying multiple-choice questions (style, what "in Kazakh" means —
noting that all three languages are mandatory, and tone of the text). **My answers (exact):**

> Style: «Хочу чтобы была эстетика лилии и лотоса.Такой тихий и комфортный сайт в розовых зеленых и синих оттенках.Вайб моря который достаточно серьезен и вайб цветов который мягкий и комфортный»
> Kazakh: «Переписать казахский текст»
> Text: «Более профессиональный»

**Output:** commit `f3a7ead` — new "lotus & sea" design (original lotus illustration, soft pink/green/blue palette,
petal markers, footer wave, floating animation), all texts rewritten in a professional tone, Kazakh rewritten from
scratch. Tests: 25/25.

**My evaluation:** The assistant did not remove Russian and English, because three languages are a requirement —
correct. The new design matches what I described; I checked that the text colours still pass contrast (T-15).

---

## Exchange 9 — Content from the study plan and a darker design (12:46–12:56)

**Prompts (exact):**

> в портфолио  нужно поменять все на мой РУП.Там все предметы которые я прошла на первом и втором курсе  и еще нудно добавить то что я сейчас прохожу.Жобалар нужно добавить мой проект StudySync который мы делала на вебке в прошом семестре с подругой.Нужно поменять хобби и белестер
>
> *(with a photo of my official study plan, RUP)*

> приведи сайт к этому вайбу и сделай темнее ато светлый сайт какой то не интересный
>
> *(with a screenshot of my Pinterest moodboard: night skies, mountains, sunsets over the sea, bold motivational typography)*

**Response:** the assistant asked for details it could not know (what StudySync does, the stack, my role, whether
to name my teammate, names of the electives), then: listed all RUP courses with codes and descriptions
(1st–2nd year completed, 5th semester in progress, electives included), added StudySync as a team project of two
without my teammate's name, and created a dark "dusk over the lake" theme with an original illustration. It did
not copy any picture from the moodboard. Defect D-04 (Russian menu on two lines) was found from a screenshot and
covered by the new test T-26. Tests: 26/26.

**My evaluation:** Course descriptions were drafted from course titles, so I checked them against what we
actually studied. The dark design matches my moodboard much better.

---

## Exchange 10 — Final design from a second moodboard (13:10)

**Prompt (exact):**

> мне все еще не нрав как выглЯдит сайт сделай дизайн как на фото
>
> *I still don't like how the site looks; make the design like in the photo.* (with a screenshot of Pinterest
> examples of Japanese-style web design: pink palette, cherry blossoms, a red sun, huge bold headlines,
> "Learn more →" pill buttons)

**Response:** a "sakura editorial" theme in the same style, with an original cherry-blossom branch and sun
drawn in SVG by code (no picture from the screenshot used), a sakura logo, uppercase display headlines, a pill
button "View portfolio →" in three languages and falling petals. The automated tests found a new defect D-05
(horizontal scroll at 320 px), which was fixed; T-23 was extended to all pages. Tests: 26/26.

**My evaluation:** This is the style I wanted. I learned that every visual change has to be tested again:
the new big headlines broke the layout on small phones, and only the automated test noticed it.

---

## Exchange 11 — More serious, darker, Japanese style (13:20)

**Prompt (exact):**

> мне не нравится что это всям притарно и сладко тоесть цвета слишком милые я хочу больше серьезности и темных цветов как синий серый и тд я хочу больше японсого вайба и синими и темными цветами
>
> *I don't like that it is all sugary and sweet — the colours are too cute. I want more seriousness and dark
> colours like blue, grey, etc. I want more of a Japanese vibe with blue and dark colours.* (with screenshots of
> dark Japanese-style web designs: a huge "JAPAN" title behind a mountain, a blue sky with clouds)

**Response:** a final "night mountain" theme: my name in huge uppercase letters with an original snow-capped
mountain rising in front of them, dark indigo and slate colours, washi-cream text, one red sun as the only warm
accent, an outlined button, numbered sections and monospace labels. All graphics drawn in SVG by code; nothing
copied from the screenshots. Tests: 26/26.

**My evaluation:** Finally the style I imagined — calm, serious and modern. I checked it on my phone.

---

## Exchange 12 — Design questions, copyright and the final banner (13:25–14:48)

**Prompts (exact, in order):**

> давай сначала полностью разберемся с дизайном сайта спроси у меня вопросы ато то что делаешь мне конкретно не нравится

> *(answers to multiple-choice questions)* reference «Голубое небо и облака»; background «Тёмный (тёмно-синий/графит)»; font «Современный тонкий»; dislike «Рисунок горы/пейзажа»; then «Не нравится небо/облака» → «Своё фото неба/природы»

> *(a kitten photo; to the question about its author: «Нет, из Pinterest/интернета»)*

> мне нравится эта эстетика но я считаю нужно добавить баннер на главный экран.добавь фото которое я скинула на фон где написано имя и хочу   чтобы ты сделал это фото тож темным *(with a downloaded koi drawing)*

> помтавь прям это фото на фон только сделай пмод дизайн сайта и темнее

> да свабодная лизенция брала с пинтерест *(the pin page showed no licence)*

> тогда нарисуй прям точь в точь так но темным

> тогда придумай мне идею что  делать

> сделай фон таким *(a Gemini recolour of the same drawing)*

**Responses (summary):** the assistant asked structured questions instead of guessing and built a version for each
answer. It **declined** to publish the kitten photo, the Pinterest koi drawing, an exact redraw of it and the
Gemini recolour, because the author and licence were unknown and the recolour copied the original composition; it
explained that the assignment requires the source and licence of every image (T2). It offered legal alternatives
and a way to use AI honestly — a new Gemini chat with a **text-only** prompt:

> Wide 16:9 website banner, deep dark navy-black background. Two koi fish swimming in a circle on the right side: one silver-white, one dark slate-grey, with long flowing ribbon-like fins, delicate fine-line ink illustration style. Thin red hatched lines of mist that look like distant mountains. A few white line-drawn blossoms. The left half is mostly empty dark space for text. Calm, elegant, Japanese ink style. No text, no letters, no watermark.

The owner generated the banner image this way (confirmed in the chat: «Gemini, новый чат, только текст»). The
assistant resized it, removed its metadata and placed it behind the name. Tests: 26/26.

**My evaluation:** I was annoyed at first that the assistant refused the pictures I liked, but it was right: the assignment requires the author and licence of every image, and copying could fail the whole work. Generating my own banner from a text prompt solved it, and the final design is the one I wanted.

---

## Exchange 13 — Photo timeline, theme switch and water animation (14:50–15:39)

**Prompts (exact):**

> мне все нравится теперь дай зипку с этим дизайном я посмотрю и емсли что скажу что менять и обязательно должна быть темная тема и можешь мсделать переключатель на светлую тему

> оно не выглядит как  ты скинул *(screenshot of the deployed site: new pages with an old stylesheet)*

> почему только главный экран в этом стиле? поменяй все страинцы в один стиль

> на эту страницу хочу добавить свои фотки с разных времен по хронолгоии  начиная с 11 класса и до сейчас как можно сделть покажи как будет выглядеть и я скину сови фотки

> тут по очереди с 11 класса до 3 курса *(four own photos)*

> я хочу чтобы на сацйте была анимация и чтобы рыби естественно двигались и по всему сайту была такая анимация чтобы как будто вода движется  когда капли падают

> нормально но сделай так чтобы было много движении воды при касании  и нажатии

**Responses (summary):** dark/light theme switch (FR-12, T-27); fix of defect **D-06** (the live site served a
stale cached stylesheet → versioned asset URLs); the banner on every page; a mock-up of the photo timeline with
placeholders, then the owner's four photos — cropped, other people at the edge of one photo removed, EXIF/GPS
metadata stripped, alt text in three languages; the page-weight test corrected to count photos; the pond
animation (FR-13, T-28) with swimming koi, drops, splash and ripple trail, disabled for reduced motion. Tests: 28/28.

**My evaluation:** The photo timeline and the water animation make the site personal. Testing on the real site was important: I found the stale stylesheet (D-06) myself, and my tester found that my face was cut off on the phone (D-07). Both were fixed quickly.

---

## AI-use record (summary)

| Tool & date | Prompt summary | Output used | Problems found | Changes made | Verification sources |
|---|---|---|---|---|---|
| Claude Opus 5.5, 06.12.2026 | Explain TSIS PDF | Task summary | — | — | Assignment PDF |
| same | My personal data | Requirements, design, first code | Missing facts → TODO | AI asked instead of inventing | My own knowledge |
| same | Hobbies, work, school, e-mail | Trilingual content, site v1 | Typo in Kazakh | Fixed (D-01) | Test T-09, own reading |
| same | Write and run tests | 25 checks | False positive (D-02) | Fixed | Test output files |
| same (separate agent) | Code review | 12 findings | Wrong cookie claim, hidden content, small tap targets | 8 accepted, 3 corrected, 1 rejected | InfinityFree forum, Chrome measurements |
| same | Apply review | Iteration 2 | Mobile layout glitch (D-03) | Fixed | Screenshots, tests 25/25 |
| same | Dislike of design and text | Redesign "lotus & sea", professional texts | Kazakh text unnatural | Rewritten | Own reading, tests 25/25 |
| Claude + Google Gemini | Design questions; Pinterest images; Gemini text-only prompt | Final "koi at night" banner | Third-party images (copyright) | Rejected; own Gemini image used | Pin page (no licence), owner's confirmation |
| Claude | Theme switch, photos, animation | FR-12, FR-13, photo timeline | Stale CSS on live site (D-06); other people in a photo | Versioned assets; photo cropped | Live site check by owner, tests 28/28 |
| same | Too sweet → dark Japanese style | Final "night mountain" theme | Mobile header wrapped | Fixed | Tests 26/26, screenshots |
| same | Second moodboard (sakura web design) | "Sakura editorial" theme | Overflow at 320 px (D-05) | Fixed, T-23 extended | Tests 26/26, screenshots |
| same | RUP photo, StudySync, moodboard | Full course list, StudySync, dark theme | Course descriptions drafted from titles; RU menu wrapped (D-04) | Checked by me; fixed + test T-26 | RUP, screenshots, tests 26/26 |
