# Стартовые промпты для Claude Code

Каждый промпт копируй в Claude Code **как есть** и сохраняй (это первые записи AI-лога).
Перед первым промптом заполни всё в квадратных скобках.

---

## Промпт 1. Планирование (AI-01, planning)

```
Use the skills tsis-requirements-design and ai-evidence-log.

I am building my TSIS #01 personal website for CSCI2208 Software Engineering (KBTU).
Read AGENTS.md first.

Facts about me (use ONLY these, do not invent anything):
- Name to show: [Имя Фамилия]
- KBTU, School of [название школы/факультета], major: Information Systems, [курс] year
- Previous high school: [школа, город] (graduated [год])
- Completed subjects I want to show: [список, 5-8 предметов + 1 строка о каждом]
- Interests / hobbies: [...]
- Achievements: [только реальные: хакатоны, олимпиады, сертификаты]
- Extracurricular: member of the dormitory student council, [...]
- Projects: [название — что делает — стек — ссылка если можно публиковать]
- Future plans: [например: QA engineer / backend developer, стажировка ...]
- Public contact: [публичный email], [LinkedIn], [GitHub]
- Do NOT publish: phone, address, grades and average score, IIN, documents.

Create docs/requirements.md (scope, audience, constraints, risks, exclusions,
≥8 FR, ≥6 NFR, ≥6 user stories with Given/When/Then AC, backlog with 2 iterations),
docs/content-inventory.md and docs/privacy-ethics.md.
Ask me about anything that is missing before writing it.
```

## Промпт 2. Концепция и дизайн (AI-02, planning/design)

```
Use the skills site-concept and tsis-requirements-design.
Propose 3 distinctive concepts for my site based on my interests, wait for my choice,
then write docs/design-direction.md, docs/design.md (sitemap, low-fi wireframes desktop+mobile,
architecture, language switching, storage, ≥2 design decisions with trade-offs)
and Mermaid diagrams in docs/diagrams/ (sitemap, sequence of language switching, component diagram).
```

## Промпт 3. Первая версия (AI-03, implementation) — это «exact initial prompt» для Task 4

```
Use the skills frontend-design, site-concept, trilingual-i18n, signature-features and privacy-guard.
Implement the first complete version in site/ following AGENTS.md, docs/requirements.md,
docs/design.md and docs/design-direction.md.
- Pages (same set in kk/, ru/, en/): index, education, portfolio (subjects + projects),
  life (hobbies, achievements, extracurricular), plans, contact (form + privacy statement); plus 404.html.
- Full Kazakh, Russian and English text, translated titles and meta descriptions.
- 3-4 signature features from signature-features that fit the chosen concept.
- Then run check_i18n.py and privacy_scan.py and fix every ERROR/HIGH.
Commit in small meaningful steps referencing FR IDs.
```

## Дальше

- AI-04 testing: `Use qa-traceability and webapp-testing. Run all tests ...`
- AI-05 debugging: опиши конкретный найденный баг и попроси исправить.
- AI-06 refactoring: `Refactor CSS/JS for maintainability without changing behaviour ...`
- AI-07 review: `Use agentic-review ...`
- Деплой: `Use infinityfree-deploy ...`
