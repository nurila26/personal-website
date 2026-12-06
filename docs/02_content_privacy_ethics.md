# T2. Content, privacy and ethical review

## 1. Content inventory (all three languages)

| # | Content item | Page | KK | RU | EN | Source / owner |
|---|---|---|---|---|---|---|
| C-01 | Name, short introduction, career goal | Home | ✔ | ✔ | ✔ | Nurila Ongarova (self-written, AI-edited, reviewed by owner) |
| C-02 | Key facts (KBTU, 3rd year, 3 languages) | Home | ✔ | ✔ | ✔ | Owner |
| C-03 | KBTU, Information Systems, 3rd year | Education | ✔ | ✔ | ✔ | Owner |
| C-04 | Secondary School No. 99, Baikonur | Education | ✔ | ✔ | ✔ | Owner |
| C-05 | All courses of the individual study plan (RUP): 1st and 2nd year completed, 5th semester in progress, with codes and descriptions | Portfolio | ✔ | ✔ | ✔ | Course list and codes: owner's official study plan (RUP); descriptions: AI draft based on course titles, checked by owner. No grades published |
| C-06 | Projects: StudySync (team of 2, Web Development course; owner's part: Django back-end) and this website | Portfolio | ✔ | ✔ | ✔ | Owner; teammate is not named (no consent requested), source code of StudySync not published |
| C-07 | Hobbies: volleyball, hiking, singing, series & anime | Activities | ✔ | ✔ | ✔ | Owner |
| C-08 | Milestones (completed courses, first public website) | Activities | ✔ | ✔ | ✔ | Owner — no competition awards yet, stated honestly |
| C-09 | Mathematics curator at Juz40 (UNT preparation) | Activities | ✔ | ✔ | ✔ | Owner |
| C-10 | Plans: systems / business analyst roadmap | Plans | ✔ | ✔ | ✔ | Owner |
| C-11 | University e-mail, GitHub link | Contact | ✔ | ✔ | ✔ | Owner |
| C-12 | Privacy statement | Contact | ✔ | ✔ | ✔ | Owner |
| C-13 | Navigation, buttons, page titles, meta descriptions, skip link, 404 text | All | ✔ | ✔ | ✔ | Owner (UI strings in `content/*.json` → `ui`) |
| C-14 | Logo and favicon (red sun over a mountain), night sky, snow-capped mountain, forest hills; moodboards used only as inspiration, none of their images used | All / Home | — | — | — | Original SVG made in code for this project (MIT) |
| C-15 | Four photos of the owner (Grade 11, 1st, 2nd, 3rd year) on the Education page | Education | ✔ alt | ✔ alt | ✔ alt | Owner's own photos, supplied by her for publication. Cropped to 4:5 and resized to 640×800; re-encoded so EXIF/GPS metadata is removed; other people visible at the edge of the 1st-year photo were cropped out. A kitten photo and a koi drawing from Pinterest were rejected (unknown author/licence). |
| C-16 | Third-party icons, fonts, certificates | — | — | — | — | **None used.** System fonts only. |

## 2. Classification of personal details

| Detail | Class | Decision |
|---|---|---|
| Full name | Public | Published |
| University, major, year of study | Public | Published |
| Previous school (number and city) | Public | Published (no years of study, no class) |
| Completed subjects | Public | Published (names and topics only) |
| Grades, GPA, transcript | Private | **Omitted** (brief forbids grades) |
| Hobbies | Public | Published |
| Part-time work at Juz40 (role only) | Public | Published without salary, schedule or students' names |
| University e-mail | Public (professional) | Published — institutional address, not personal |
| GitHub username | Public | Published |
| Personal e-mail, phone, messengers | Private | **Omitted** |
| Home address, city of residence | Private | **Omitted** |
| Date of birth, IIN, passport/ID numbers | Private | **Omitted** |
| Photos of the owner | Public (owner's decision) | Published: four photos, no location metadata, no documents or other people in frame |
| Information about other people (students, colleagues, friends) | Private (third parties) | **Omitted** — the StudySync teammate is described only as "team of 2", without name or photo, so no third-party personal data is published |

## 3. Privacy and ethical risk assessment

| Risk | Example on this site | Likelihood | Mitigation |
|---|---|---|---|
| **Oversharing** | Listing school + city + hobbies + photos could help identify or locate a person | Medium | Only the city of the school (not of residence) is given; photo GPS/EXIF metadata removed; no documents, addresses or other people in photos; no dates of birth |
| **Copyright** | Using stock photos, icon packs or copied texts | Low | Only original SVG graphics and system fonts; all texts written for this site; code licensed MIT; reuse table in T3 |
| **False claims** | AI suggesting invented awards, projects or exaggerated skills | High (AI tends to embellish) | AI was instructed not to invent facts; "Achievements" replaced by honest "Milestones" because there are no awards yet; only real projects are listed (StudySync and this site), and the owner's own contribution in the team project is stated precisely (back-end only); subject descriptions checked by the owner |
| **Bias in generated text** | Generic, gendered or culturally one-sided wording; weaker quality in Kazakh than in English | Medium | Owner reviewed all three languages; Kazakh text checked separately; neutral professional tone; automated check T-09 found a mixed-alphabet typo in Kazakh |
| **Account security** | Hosting/GitHub accounts taken over and site defaced | Medium | Strong unique passwords and two-factor authentication on GitHub and InfinityFree accounts; FTP/hosting passwords never stored in the repository (automated check T-14); no login on the site itself, so no visitor credentials to leak |
| **Visitor privacy** | Tracking visitors | Low | No cookies, analytics, forms or third-party scripts; one `localStorage` key stores only the language code |

## 4. Contact method

The Contact page offers the **university e-mail** (`mailto:` link) and the **GitHub profile**. No form is used,
so visitors' data is never stored by the site, and no personal phone number or personal e-mail is exposed.
