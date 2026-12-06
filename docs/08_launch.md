# T8. Deployment, launch evidence and reflection

## 1. Deployment

| Item | Value |
|---|---|
| Hosting | InfinityFree, free plan (no purchases) |
| Public URL | PENDING_URL |
| HTTPS | Free SSL certificate issued in the InfinityFree panel; HTTP → HTTPS redirect in `.htaccess` |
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
- Free SSL certificates must be renewed periodically; for this reason HSTS is not enabled.
- `mod_headers` support on free accounts is not guaranteed; the security headers in `.htaccess` are applied only
  if the host allows them.
- Free plans have daily hit limits and can be suspended for inactivity.
- PHP `mail()` is not available — one reason the site has no contact form.

## 6. Reflection

PENDING_REFLECTION
