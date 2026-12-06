---
name: privacy-guard
description: Protect the student's privacy and keep content truthful — scan the site and repo for phone numbers, addresses, grades/GPA, ID numbers, secrets, placeholder text and fabricated claims, and maintain the public/private/omitted content classification. Use before every commit, before deployment, and whenever personal content, photos or contact details are added.
---

# Privacy and truthfulness guard (Task 2, part of Task 4 and Task 6)

## Forbidden on the public site (TSIS rule)

Private identifiers (ИИН/IIN, student ID card scans), home address, phone number,
**grades and GPA**, documents (certificates with personal data, passports),
private photos, other people's photos or names without their permission.

## Required content classification

Maintain `docs/content-inventory.md` with one row per content item:

| ID | Item | KK | RU | EN | Source / owner | Licence | Class |
|---|---|---|---|---|---|---|---|
| C-01 | Short bio | ✓ | ✓ | ✓ | student | own | public |
| C-07 | GPA | – | – | – | — | — | omitted |

Class is exactly one of `public`, `private` (not on the site, or only behind real
authentication), `omitted`. Every photo, icon, font, certificate and external item
has a source, owner and licence. Any third-party asset also goes into `LICENSES.md`.

## Truthfulness

- Never invent achievements, certificates, numbers, job titles, olympiad wins,
  "years of experience" or testimonials. If a fact is missing, ASK the student
  or leave a clearly marked TODO that the scan below will catch.
- Generated text must be checked for bias and exaggeration ("expert",
  "world-class", "passionate rockstar"). Prefer concrete, modest statements.

## Contact method

A professional channel that does not expose unnecessary personal data: e.g. a
dedicated email or LinkedIn/GitHub links, plus a short privacy statement
("This site uses no cookies/analytics; the form only opens your email client").
No phone number.

## Automated scan

```bash
python3 .claude/skills/privacy-guard/scripts/privacy_scan.py . --allow-email you@example.kz
```

Pass the student's chosen public email with `--allow-email` so it is not flagged.
Fix every HIGH finding. Report MEDIUM findings to the student and record the
decision.

## Done when

Scan has no HIGH findings, `docs/content-inventory.md` and the privacy & ethics
risk assessment in `docs/privacy-ethics.md` exist (oversharing, copyright, false
claims, bias in generated text, account security — each with mitigation).
