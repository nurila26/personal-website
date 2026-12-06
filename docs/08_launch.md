# T8. Deployment, launch evidence and reflection

## 1. Deployment

| Item | Value |
|---|---|
| Hosting | InfinityFree, free plan (no purchases) |
| Public URL | https://nurila.free.je |
| HTTPS | Free subdomains are automatically protected by InfinityFree's system-wide SSL certificate (custom certificates are no longer offered for them); HTTP → HTTPS redirect in `.htaccess` |
| Upload method | InfinityFree File Manager → `htdocs/` → *Upload & Unzip* of the release archive (`dist/` contents incl. `.htaccess`) |
| Release | Git tag `v1.0`, final commit `PENDING_COMMIT` |
| Launch date | 2026-12-06 |
| Repository | PENDING_REPO |

## 2. Post-deployment checks (manual tests on the public URL)

PENDING_MANUAL

## 3. User test with another person

PENDING_USERTEST

## 4. Screenshots

![Home page, Kazakh, desktop](evidence/kk-index-desktop.png)

![Mobile menu open, Kazakh](evidence/kk-mobile-menu-open.png)

![Portfolio, Russian, mobile](evidence/ru-portfolio-mobile.png)

![Contact and privacy statement, English, desktop](evidence/en-contact-desktop.png)

![Custom 404 page](evidence/404.png)

PENDING_LIVE_SCREENSHOTS

## 5. Hosting limitations

- InfinityFree's browser security system adds a JavaScript check and a `__test` cookie; some bots, link
  previewers and command-line tools (e.g. `curl`) receive the check page instead of the site.
- The SSL certificate of a free subdomain is a system-wide certificate managed by InfinityFree; the owner cannot install or renew it, so HSTS is not enabled.
- `mod_headers` support on free accounts is not guaranteed; the security headers in `.htaccess` are applied only
  if the host allows them.
- Free plans have daily hit limits and can be suspended for inactivity.
- PHP `mail()` is not available — one reason the site has no contact form.

## 6. Reflection

When I wrote the first prompt, I expected the AI to simply "make a website". What actually happened was much closer to a real software project, and the biggest change from the first prompt to the launch was in what I understood an AI-assisted project to be.

At the start I gave the assistant the assignment PDF and a few lines about myself. It did not generate a site straight away: it summarised the requirements, pointed out that the deadline was the same day, and asked me questions it could not answer itself — my hobbies, whether I have achievements, which languages we used in PP1 and PP2, the city of my school. I had no awards and no published projects, and I was a little worried that the site would look empty. Instead of inventing something, we replaced "Achievements" with honest "Milestones", listed every course from my official study plan, and described only real projects: StudySync, a team project where I built the Django back-end, and this website. I now think this was the most important engineering decision of the whole work: a personal website is a set of claims about a real person, and every claim must be true.

The first usable version appeared quickly, but it was not the final product. The structure changed several times. The design moved from "one long page" to six pages per language, because each page needs its own title, URL and `lang` attribute. The content moved out of HTML into one JSON file per language, so translations cannot drift apart: the build stops if a page, a section or a button text is missing in any language. After I saw the first published version, I did not like it: it looked too strict, and the Kazakh text sounded translated. We changed the whole visual identity to a calm "lotus and sea" style and rewrote the texts in a professional tone.

What I verified: I read all three language versions myself and corrected wording that sounded like a direct translation. The automated tests checked 25 things, from links and language switching to contrast and page width on a phone. They found a typo I would never have seen — the Kazakh word "Өткен" had been typed with Latin letters. The independent AI review then found problems that the tests had missed: the privacy statement promised "no cookies", although InfinityFree itself sets a `__test` cookie, and if the JavaScript file failed to load, the page content would stay invisible. I did not accept every suggestion. I rejected automatic language discovery because it adds complexity for three fixed languages, and I did not enable HSTS, because the HTTPS certificate of my free subdomain is controlled by the host, and any problem with it would lock visitors out. Checking these suggestions myself — in the InfinityFree forum and by blocking the script in the browser — taught me that AI output, including an AI review, is a hypothesis that needs evidence.

Remaining limitations: the site depends on a free host with an anti-bot check, hit limits and certificates that need renewal; security headers may not be applied on the free plan; the StudySync source code is not public, so visitors cannot check it; and the Kazakh text was checked by me, not by a professional editor.

My next improvement will be to publish the StudySync back-end (with my teammate's agreement) and add my course projects to the Portfolio with short case studies written like an analyst would write them: problem, requirements, solution and result. This connects the website directly to my goal of becoming a systems or business analyst.

*(604 words)*
