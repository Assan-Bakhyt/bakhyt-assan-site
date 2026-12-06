---
name: infinityfree-deploy
description: Prepare, deploy and verify the TSIS release on InfinityFree free hosting (free subdomain, HTTPS, File Manager/FTP upload to htdocs), tag the release and record launch evidence for 04_Demo.txt. Use when preparing a deployable build, deploying, or collecting launch evidence (Task 8).
---

# Deployment and launch on InfinityFree (Task 8)

Do NOT buy hosting, domains or subscriptions. Free InfinityFree subdomain only.

## 1. Make the build hosting-ready

- Everything to upload lives in `site/`. Static HTML/CSS/JS only.
- PHP `mail()` cannot be relied on for free hosting, so the contact form validates
  on the client and opens the visitor's mail client (`mailto:`) — record as a
  design decision and a known limitation.
- Add `site/.htaccess`:

```apache
AddDefaultCharset UTF-8
DirectoryIndex index.html
ErrorDocument 404 /404.html
RewriteEngine On
RewriteCond %{HTTPS} off
RewriteCond %{HTTP:X-Forwarded-Proto} !https
RewriteRule ^ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]
```
  If the HTTPS redirect causes a redirect loop on the host, remove the three
  Rewrite lines and document it as a hosting limitation.
- Add `site/robots.txt` and `site/sitemap.xml` (all pages × 3 languages).
- Relative or root-relative links only; no `localhost` URLs. Run
  `check_i18n.py` and `privacy_scan.py` — both must pass.

## 2. Deploy (the student does these steps in the browser)

1. InfinityFree → Create Account → choose a free subdomain (e.g. `<name>.freedev.app`).
2. Open File Manager → `htdocs`. Delete the default placeholder file if present.
3. Upload the CONTENTS of `site/` into `htdocs` (Upload & Unzip, or FTP with FileZilla).
4. Check HTTPS. If the certificate is not active, issue the free SSL certificate in
   the client area ("SSL Certificates"), then re-check. New subdomains/SSL may take
   time to activate — deploy early.

## 3. Verify on the PUBLIC URL (not localhost)

Every language, every nav path, every asset, the form, the 404 page, mobile
layout, Kazakh letters, http → https. Run the deployed-site tests from
`qa-traceability` and save screenshots to `docs/evidence/deployed/`.

## 4. Release and launch record

```bash
git tag -a v1.0 -m "TSIS #01 release"
git push --tags
git rev-parse HEAD     # final commit identifier
```
Also attach a zip of `site/` as a release archive (backup).

Write `04_Demo.txt`:
```
Public URL: https://<subdomain>
Final commit: <hash>  (tag v1.0)
Launch date: 2026-12-06
Vibe-coding platform / AI tools: Claude Code (<model>), ...
Test credentials: not applicable (no login)
Known limitations: <hosting limits, mailto form, untranslated items if any, ...>
```
Never put passwords for hosting, email or repositories anywhere in the submission.

Write `docs/launch.md`: URL, commit, date, screenshots (desktop + mobile, all three
languages), hosting limitations.
