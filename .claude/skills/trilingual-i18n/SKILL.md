---
name: trilingual-i18n
description: Build and verify the complete Kazakh / Russian / English versions of the TSIS website — folder structure, lang attributes, language switcher that keeps the current page, glossary, metadata and automated completeness checks. Use whenever creating or editing any page, text, button, form message or page title.
---

# Three-language experience (Task 5)

Untranslated or misleading text counts as an incomplete requirement.

## Architecture (static, works on InfinityFree without a backend)

```
site/
  index.html            # language chooser (links to /kk/ /ru/ /en/), no content duplication
  kk/index.html, kk/education.html, ...   lang="kk"
  ru/index.html, ru/education.html, ...   lang="ru"
  en/index.html, en/education.html, ...   lang="en"
  assets/ (shared css, js, img, fonts)
  404.html              # three-language error page
```

Same file names in every language folder. Shared CSS/JS; only text differs.
Record this as design decision DD-02 "Language switching" (alternatives: one page
+ JSON dictionary with JS; trade-off: duplication vs. no-JS reliability, correct
`lang` and metadata per page, better SEO).

## Every page must have

- `<html lang="kk|ru|en">` and `<meta charset="UTF-8">` as the first element in `<head>`
- translated `<title>` and `<meta name="description">`
- `<link rel="alternate" hreflang="kk|ru|en" href="...">` for all three versions
- a language switcher in the header that links to **the same page** in the other
  languages, marks the current one with `aria-current="true"`, and uses the
  language's own name: **Қазақша · Русский · English**
- translated: navigation, buttons, alt texts, form labels, placeholders,
  validation and error messages, footer, privacy statement, 404 text

## Translation rules

- Keep `docs/glossary.md`: one row per key term in KZ / RU / EN (e.g.
  Information Systems → Ақпараттық жүйелер → Информационные системы; KBTU →
  ҚБТУ → КБТУ). Use the same term everywhere.
- Machine translation may assist, but the student must review Kazakh text.
  Mark any sentence the student has not yet reviewed with `<!-- REVIEW-KK -->`
  and list them in the final summary; never silently ship it.
- Kazakh uses specific letters ә ғ қ ң ө ұ ү һ і. Use them correctly
  (not Latin look-alikes or Russian substitutes such as "к" for "қ").
- Do not translate proper names of courses/projects if the official name is English.

## Automated check

Run after every change to pages:

```bash
python3 .claude/skills/trilingual-i18n/scripts/check_i18n.py site
```

It checks: same file set in kk/ru/en; `lang` and UTF-8; non-empty translated
`<title>`/description that differ between languages; switcher links to the same
page; hreflang alternates; long identical text blocks across languages
(= likely untranslated); Kazakh pages actually contain Kazakh-specific letters;
leftover `REVIEW-KK` markers. Fix every ERROR; explain every WARNING.

## Done when

The script prints no ERROR, the glossary exists, and the student has confirmed
the Kazakh text was reviewed.
