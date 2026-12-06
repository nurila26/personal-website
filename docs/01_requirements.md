# T1. Requirements baseline and Agile plan

Project: personal website of **Nurila Ongarova**, 3rd-year Information Systems student at KBTU.
Version: 1.0 · Date: 2026-12-06

## 1. Target audience

| Audience | What they need |
|---|---|
| KBTU teacher and teaching assistants | Check required content, three languages, engineering evidence |
| Internship / junior analyst recruiters | Quickly see education, completed subjects, projects and career goal |
| Classmates and project partners | Find GitHub profile and areas of interest |
| Kazakh-, Russian- and English-speaking visitors | Read the whole site in their own language |

## 2. User goals

1. Understand in under 30 seconds who Nurila is, where she studies and what she wants to become.
2. Read the same content in Kazakh, Russian or English and switch at any time without losing the current page.
3. See evidence of skills: completed subjects and projects.
4. Find a safe way to contact Nurila (professional link) without exposing private data.

## 3. Scope

**In scope:** 6 public pages (Home, Education, Portfolio, Activities, Plans, Contact) × 3 languages,
language switcher, responsive layout, accessibility basics, custom 404 page, HTTPS on InfinityFree,
static build script, documentation.

**Exclusions (out of scope):**

- Authentication and private areas (optional in the brief; not implemented, so no private photos are stored).
- Server-side contact form and database (InfinityFree free plan blocks outgoing mail; avoids storing visitors' personal data).
- Grades, transcripts, phone number, home address, personal ID numbers, documents.
- Analytics, cookies, third-party trackers.

## 4. Constraints

- Hosting: InfinityFree free plan and free subdomain only; nothing may be bought.
- Free AI tool tiers only.
- Individual work; content must be truthful.
- Deadline: 2026-12-06 23:59:59.
- Must work on desktop and mobile browsers (Chrome, Firefox, Safari, Edge).

## 5. Risks

| ID | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| R-01 | AI invents facts (fake achievements, wrong course descriptions) | High | High | Every claim checked by the owner; content kept in reviewed JSON files |
| R-02 | Bad or machine-like Kazakh translation | Medium | High | Owner reviews all three languages; consistent glossary |
| R-03 | Oversharing personal data | Medium | High | Data classification table (T2); no phone/address/grades |
| R-04 | InfinityFree downtime or SSL delay | Medium | Medium | Source in Git, local build, documented in 04_Demo.txt |
| R-05 | Deadline (same-day delivery) | High | High | Small static architecture, no frameworks, two short iterations |
| R-06 | Copyright problems with images/icons | Low | Medium | Only own SVG graphics; no stock photos |

## 6. Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-01 | The Home page shows a short introduction (name, university, major, goal) and a clearly visible language selector. | Must |
| FR-02 | The Education page shows KBTU, the major (Information Systems), the year of study and the previous high school. | Must |
| FR-03 | The Portfolio page lists completed subjects, each with an accurate one-sentence description of what was learned. | Must |
| FR-04 | The Portfolio page shows projects / evidence of skills with links only when they are safe to publish. | Must |
| FR-05 | The Activities page shows hobbies, achievements and extracurricular activities. | Must |
| FR-06 | The Plans page describes future study and career plans. | Must |
| FR-07 | The Contact page shows professional links and a short privacy statement. | Must |
| FR-08 | Every page has a language switcher (KK / RU / EN) that opens the **same** page in the chosen language. | Must |
| FR-09 | The root URL sends the visitor to the last chosen language, otherwise to the browser language, otherwise to Kazakh. | Should |
| FR-10 | Every page has the same main navigation, and the current page is marked (`aria-current="page"`). | Must |
| FR-11 | A non-existent URL shows a custom 404 page in three languages with links back to the home pages. | Should |
| FR-13 | Every page shows a calm "pond" animation: koi swim in the background, drops create rings on the water, a click creates a ring the fish swim to; banner images ripple slightly. The animation is off when the visitor prefers reduced motion and pauses in hidden tabs. (Owner's request.) | Could |
| FR-12 | The site uses a dark theme by default; a button in the header switches to a light theme, and the choice is remembered on all pages. (Added at the owner's request after checkpoint #03.) | Should |

## 7. Non-functional requirements

| ID | Category | Requirement (measurable) |
|---|---|---|
| NFR-01 | Responsiveness | Layout works from 320 px to 1920 px width without horizontal scrolling; mobile menu below 760 px. |
| NFR-02 | Usability | Any page is reachable in ≤ 1 click from any other page; language change in 1 click. |
| NFR-03 | Accessibility | WCAG 2.1 AA basics: text contrast ≥ 4.5:1, `alt` on all images, visible keyboard focus, skip link, correct `lang` attribute, `prefers-reduced-motion` respected. |
| NFR-04 | Privacy | No phone number, home address, grades, ID numbers or documents are published; no cookies, analytics or trackers. |
| NFR-05 | Security | Site served only over HTTPS (HTTP → HTTPS redirect); no secrets in the repository; security headers set where the host allows; no third-party scripts. |
| NFR-06 | Performance | Each page (HTML + every file it loads, including photos) weighs < 600 KB; photos are resized to 640×800 and lazy-loaded; no external fonts or frameworks. (Limit raised from 200 KB when the owner's photos and banner image were added.) |
| NFR-07 | Maintainability | Content is stored separately from presentation (one JSON file per language); adding a language = adding one JSON file and re-running `build.py`; build has no external dependencies. |
| NFR-08 | Internationalisation | All files are UTF-8, `<meta charset="utf-8">` is declared, Kazakh letters (ә ғ қ ң ө ұ ү һ і) render correctly on the deployed site. |

## 8. User stories and acceptance criteria

**US-01** — As a *teacher*, I want to see Nurila's education so that I can verify the required content.

- **AC-01** — *Given* I am on any page, *When* I click "Education" in the navigation, *Then* I see KBTU, the major "Information Systems", 3rd year and the previous school.

**US-02** — As a *Kazakh-speaking visitor*, I want to switch the language on any page so that I can read in my language without getting lost.

- **AC-02** — *Given* I am on the English Education page, *When* I click "ҚАЗ", *Then* the Kazakh Education page opens and `<html lang="kk">` is set.
- **AC-03** — *Given* I chose Russian earlier, *When* I open the root URL again, *Then* I am taken to the Russian home page.

**US-03** — As a *recruiter*, I want to see completed subjects and projects so that I can judge Nurila's skills.

- **AC-04** — *Given* I open the Portfolio page, *When* the page loads, *Then* I see every completed subject with a description and the project list with working links.

**US-04** — As a *mobile visitor*, I want comfortable navigation on my phone.

- **AC-05** — *Given* a 375 px wide screen, *When* I tap the menu button, *Then* all navigation links are shown, each tap target is at least 44 px high, and the page has no horizontal scroll.

**US-05** — As a *keyboard or screen-reader user*, I want the site to be accessible.

- **AC-06** — *Given* I use only the keyboard, *When* I press Tab on a new page, *Then* a "Skip to content" link appears first and every link shows a visible focus outline.
- **AC-07** — *Given* any page, *When* I inspect images, *Then* every informative image has a meaningful `alt` and decorative ones have `alt=""`/`aria-hidden`.

**US-06** — As a *visitor who wants to get in touch*, I want a safe contact method.

- **AC-08** — *Given* the Contact page, *When* I click the GitHub link, *Then* the profile github.com/nurila26 opens in a new tab, and no phone or address appears anywhere on the site.

**US-07** — As a *visitor who mistyped a URL*, I want to find my way back.

- **AC-09** — *Given* a non-existent URL, *When* I open it, *Then* a 404 page in three languages with links to each home page is shown.

**US-08** — As a *visitor*, I want to learn about Nurila's interests and plans.

- **AC-10** — *Given* I open Activities or Plans, *When* the page loads, *Then* hobbies, achievements, extracurricular activities and career plans are shown in the current language.

## 9. Prioritised backlog and iterations

| # | Item | Links | Priority | Iteration |
|---|---|---|---|---|
| B-01 | Content model (JSON per language) + build script | NFR-07 | Must | 1 |
| B-02 | Base template: header, nav, footer, language switcher | FR-08, FR-10 | Must | 1 |
| B-03 | Six pages with content in EN/RU/KK | FR-01…FR-07 | Must | 1 |
| B-04 | Responsive CSS + mobile menu | NFR-01, AC-05 | Must | 1 |
| B-05 | Deploy to InfinityFree with HTTPS | NFR-05 | Must | 1 |
| B-06 | Language memory + root redirect | FR-09, AC-03 | Should | 2 |
| B-07 | Accessibility pass (skip link, focus, contrast, reduced motion) | NFR-03 | Must | 2 |
| B-08 | 404 page, `.htaccess` (HTTPS, charset, headers) | FR-11, NFR-05 | Should | 2 |
| B-09 | Scroll animations | Brief: "animations encouraged" | Could | 2 |
| B-10 | Automated tests + agentic code review fixes | T6, T7 | Must | 2 |
| B-11 | Authentication / private gallery | Optional | Won't (this release) | — |

**Iteration 1 (MVP):** B-01…B-05 — working trilingual site with all required content.
**Iteration 2 (quality):** B-06…B-10 — accessibility, security, error handling, tests and review fixes.

### Change log per checkpoint

| Checkpoint | What was presented | Feedback / change made |
|---|---|---|
| #01 Requirements | Scope, public/private content, stories, backlog | Authentication moved to "Won't" — the brief gives no credit for a cosmetic login, and there is no private content to protect. |
| #02 Design | Sitemap, wireframes, UML, multilingual plan | Chose one page per section instead of a single long page so that each section has its own title and URL in every language. |
| #03 Prototype | First deployed version (nurila.free.je) | **Owner feedback:** the design felt too strict and the texts not professional enough; the Kazakh text sounded unnatural. **Change:** new visual identity "lotus & sea" (soft pink, green and blue, original lotus illustration), all texts rewritten in a professional tone, Kazakh rewritten from scratch (commit `f3a7ead`). Further owner reviews: dark "dusk over the lake" theme, then "sakura editorial", then "night mountain"; after structured design questions the final "koi at night" design with the owner's own Gemini-generated banner, a photo timeline, a light-theme switch and a pond animation (design history in T3 §6); portfolio replaced by the full official study plan (RUP), StudySync project added. Agentic review findings added to backlog (see T7). |
| #04 Quality | Tests, defects, corrections | Defects D-01…D-03 fixed (see T6). |
| #05 Launch | Public URL, evidence | — |
