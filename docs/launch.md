# Launch record — TSIS #01

**Status: waiting for deployment by the student** (needs the student's own
InfinityFree account; no passwords are ever written here).

| Field | Value |
|---|---|
| Public URL | https://… (fill in) |
| Hosting | InfinityFree, free plan, free subdomain (nothing purchased) |
| Final commit | `git rev-parse HEAD` → … (fill in) |
| Release tag | `v1.0` |
| Launch date | 2026-12-06 |
| AI tools | Claude Code (VS Code extension), model Claude Opus 5.5 |

## Steps

See `README.md` → Deploy. Upload the **contents** of `site/` (including `.htaccess`)
to `htdocs`, issue the free SSL certificate, then verify.

## Verification on the public URL

| Check | Result | Evidence |
|---|---|---|
| `python tests/run_tests.py --base https://<url>` (TC-01 – TC-22 on the live site) | | `docs/evidence/test-results-live.md` |
| TC-23 http → https redirect, valid certificate | | screenshot |
| TC-24 Kazakh letters on `/kk/` pages | | `docs/evidence/deployed/kk-*.png` |
| TC-25 unknown URL → 404 GAME OVER | | screenshot |
| TC-26 Lighthouse mobile `/ru/index.html` | | `docs/evidence/deployed/lighthouse-ru-mobile.html` |
| Desktop + mobile screenshots, all three languages | | `docs/evidence/deployed/` |
| Response headers (CSP, nosniff) present | | `curl -sI https://<url>/en/` |

## Hosting limitations

- Free plan bot protection may set a `__test` cookie and briefly require JavaScript
  on the very first visit (host behaviour, not the site's).
- PHP mail is unreliable on the free plan → the contact form uses `mailto:` (DD-04).
- New subdomains and SSL certificates can take time to activate.
- `sitemap.xml` is added once the final domain is known.
