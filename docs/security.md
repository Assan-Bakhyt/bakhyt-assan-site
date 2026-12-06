# Security and dependability review — TSIS #01

Date: 2026-12-06 · Scope: `site/` (static site on InfinityFree) and the public
GitHub repository.

| Area | Status | Evidence |
|---|---|---|
| **HTTPS** | `.htaccess` redirects every HTTP request to HTTPS (checks both `HTTPS` and `X-Forwarded-Proto`, because InfinityFree sits behind a proxy). The free SSL certificate is issued in the InfinityFree client area. | `site/.htaccess`; live check TC-23 (pending deployment) |
| **Security headers** | `Content-Security-Policy: default-src 'self'` with no inline scripts or styles, `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`, `X-Frame-Options: DENY`, `Permissions-Policy` | `site/.htaccess`; html has no inline `<script>`/`style=` (html-validate, code review) |
| **No HSTS (decision)** | `Strict-Transport-Security` is deliberately not sent. On a free subdomain, if the host's SSL certificate lapses, browsers that remember HSTS would lock visitors out. The HTTPS redirect in `.htaccess` sends everyone to HTTPS anyway. | Agentic review R-08 (rejected, reason in `docs/agentic-review.md`); headers checked live by TC-28 |
| **Input validation** | The only input is the contact form. It is validated in the browser (required fields, email format, ≥ 10 characters). Values are never inserted as HTML (`textContent` only) and never sent to a server: they are URL-encoded into a `mailto:` link. | `feature-contact-form.js`; TC-09, TC-10, TC-11 |
| **Authentication / authorisation** | Not implemented — out of scope (static public site, no accounts, no admin area). | `docs/requirements.md` §7 |
| **Secrets** | None needed. No API keys, passwords or FTP credentials in the repository; `.gitignore` excludes local tool folders; `privacy_scan.py` checks for key patterns. | `docs/evidence/privacy.txt` (0 HIGH) |
| **Third-party code** | The site loads no third-party scripts, styles, fonts or images (fonts are self-hosted). | TC-19 |
| **Dependencies** | The site has zero runtime dependencies. Test tools (Playwright, axe-core, html-validate) are installed outside the repository and never deployed. | `git ls-files` has no `node_modules`/`package.json` |
| **Private data** | No phone, address, grades, IIN, ID, documents or other people's names. | `docs/content-inventory.md`, TC-07, `privacy_scan.py` |
| **Graceful failure** | Unknown URL → GAME OVER page with links home (FR-14). JS off → every page readable, the timeline is a plain scrollable list, the theme switch is hidden, forms fall back to `required` + `mailto:` action. Fonts fail → monospace fallbacks in `tokens.css`. `<dialog>` not supported → the resume is a normal link to the Inventory. | TC-16, TC-20, `feature-resume.js` |
| **Clickjacking / framing** | `frame-ancestors 'none'` + `X-Frame-Options: DENY`. | `site/.htaccess` |
| **Backup of sources** | Git history on GitHub (`Assan-Bakhyt/bakhyt-assan-site`), release tag `v1.0`, and a zip of `site/` kept with the submission. | `docs/launch.md` |
| **Account security** | 2FA on GitHub and email; unique InfinityFree password; passwords never in the repository or the submission. | `docs/privacy-ethics.md` PE-06 |

## Known limitations

- InfinityFree's free plan runs a bot-protection check that may set its own
  technical cookie (`__test`) on the first visit; the site itself sets none.
  The privacy statement says so.
- Headers in `.htaccess` depend on the host's `mod_headers`; if the host ignores
  them, the site still works (no inline code), only the extra protection is lost.
  Verified on the live site after deployment (`docs/launch.md`).
- `mailto:` needs a configured mail client; the address is shown as a link too.
- Accessibility: the background icons and the resume move all the time and there is no
  pause button on the page (student decision, iteration 5). This does not meet WCAG 2.2.2
  (Pause, Stop, Hide). Visitors who need still pages get them through the system
  "reduce motion" setting, which stops every animation (TC-15, TC-30).
