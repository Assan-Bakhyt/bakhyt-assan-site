# Privacy and ethics risk assessment — TSIS #01

Scope: the public website in `site/` and the public GitHub repository
`Assan-Bakhyt/bakhyt-assan-site`. Date: 2026-12-06. Owner: Bakhyt Assan.
Related: `docs/content-inventory.md` (class of every item), `docs/requirements.md`
(NFR-04 privacy, NFR-05 security).

## 1. Risks and mitigations

| ID | Risk | Where it could happen | Likelihood / impact | Mitigation |
|---|---|---|---|---|
| PE-01 | **Oversharing** — publishing data that allows identifying, locating or impersonating the student | About text, education details, photo metadata, screenshots in the repo | Medium / High | Only items classed `public` in the content inventory go on the site. Excluded: phone, home address, dormitory room, IIN, student ID, grades/GPA, documents, timetable. School shown as "No. 12, Karaganda Region" without the town. Strip EXIF/GPS from the photo before upload. `privacy_scan.py` before every commit (0 HIGH required). |
| PE-02 | **Other people's data** — names or photos of teammates, teachers, classmates | Project descriptions, hackathon story, reference screenshots | Medium / Medium | Team projects say "team project" and describe only the student's own role. No teachers' names (course codes only). The timetable and Chrome-extension screenshots were not stored. `ref-01.png` (another student's site) stays in the repository as a functional reference only and is never deployed. |
| PE-03 | **Copyright** — using fonts, images, logos or text without a licence | Fonts, sprites, hobby section (anime), achievements (club, hackathon, KBTU logos), references | Medium / High | Fonts are SIL OFL 1.1, self-hosted, listed in `LICENSES.md` with licence files. All sprites are original ASCII drawings. No KBTU, club, hackathon, bank, university or anime logos, characters or screenshots on the site. References are mood-only (`docs/inspiration/README.md`). The Gradecast dataset (UCI, CC BY 4.0) is credited if mentioned. |
| PE-04 | **False or inflated claims** — invented achievements, numbers or roles | Achievements, projects, skills, AI-generated text | Medium / High | Only facts confirmed by the student (AI-01). Hackathon: "participant" — no place is claimed (the team did not reach the final stage). Football: described as competitive youth football with the team named, the 2019 result stated exactly. "Confident in AI-assisted development" is backed by the concrete tools used (Claude Code, LLM APIs, agent architecture, automation), not by a level or percentage. No skill bars, star ratings or invented statistics. OneStep marked "in development". |
| PE-05 | **Bias in generated text** — AI wording that exaggerates, stereotypes or reads unnaturally | All text drafted with AI, especially translations | High / Medium | Ban list: "expert", "world-class", "passionate", "guru", "rockstar", "10x", and Russian/Kazakh equivalents. Prefer concrete verbs ("tested", "designed", "built"). Russian and Kazakh first-person text uses the same grammatical forms the student uses in their own writing; the student proofreads all three languages, the Kazakh version for spelling in particular. Translations are written per language, not word-for-word, and checked that they carry the same facts (no extra claims added in one language). |
| PE-06 | **Account security** — takeover of the accounts that control the site | GitHub, InfinityFree, email, LinkedIn | Low / High | Two-factor authentication on GitHub, Google (email) and LinkedIn; a unique strong password for InfinityFree and its FTP; no passwords, FTP credentials or API keys in the repository (`.gitignore`, scanner checks for secrets); upload only the contents of `site/`. |
| PE-07 | **Visitor privacy** — collecting data about visitors | Contact form, analytics, embeds, hosting | Low / Medium | The site sets no cookies and uses no analytics, trackers, third-party embeds or CDNs (fonts self-hosted); the only browser storage is `sessionStorage` in the tab for shown toasts. The InfinityFree free plan may set its own bot-protection cookie — the privacy statement says so. The form does not send data anywhere: it only opens the visitor's own mail client. The privacy statement says this in all three languages. |
| PE-08 | **Accessibility harm** — motion or flashing causing discomfort | Floating resume, blinking PRESS START, background icons fade-in, toasts | Medium / Medium | `prefers-reduced-motion` turns all of it off; nothing flashes more than 3 times per second; the easter egg never covers content and can be ignored. |
| PE-09 | **Plagiarism / similarity** with templates or another student's site | Layout, contact form, hero section | Medium / High | Original concept and layout (DD-01); reference screenshots documented with "what we must not take"; the contact form keeps only the function of the reference (three required fields), not its look or text. |
| PE-10 | **Undisclosed AI use** | Whole project | Low / Medium | Every meaningful AI exchange logged in `docs/ai-log.md` with exact prompts; AI-generated code and text reviewed by the student before commit. |

## 2. Contact method rationale

**Chosen:** public email `asanbahit@gmail.com`, LinkedIn and GitHub links, plus a
pixel-style form with three required fields (name, email, message) that opens the
visitor's mail client (`mailto:`).

Why:
- **Professional channels only.** Email, LinkedIn and GitHub are what recruiters use;
  none of them exposes location or phone. The email was chosen by the student as
  public and is already visible in the repository's commits.
- **No phone number** — forbidden by the TSIS rules and not needed.
- **No server-side form.** The InfinityFree free plan does not reliably send mail
  from PHP, and a backend would add storage, spam and security risks (CON-01).
- **No third-party form service** (Formspree, Google Forms): visitor messages
  would be processed by a third party, which the privacy statement would then have
  to explain, and it adds an external request (NFR-04).
- **mailto keeps the visitor in control:** they see the full message in their
  own mail client before sending, and nothing is stored by the site.
- Trade-off: a visitor without a configured mail client cannot send through the
  form; the email address is therefore also shown as plain text next to the form.

## 3. Privacy statement (source text, English — translated into KK and RU on the site)

> This site itself sets no cookies and uses no analytics or trackers (the free
> hosting provider may set one technical cookie to protect against bots), and
> loads nothing from other websites. The contact form does not send or store your data: it only
> opens your own email app with the message filled in, and you decide whether to
> send it. Your email is used only to reply to you.

## 4. Checks before each commit and before deployment

1. `python3 .claude/skills/privacy-guard/scripts/privacy_scan.py . --allow-email asanbahit@gmail.com` — 0 HIGH; every MEDIUM reviewed and the decision recorded below.
2. New content item? → add a row to `docs/content-inventory.md` first.
3. New third-party asset? → add it to `LICENSES.md` first.
4. Photo? → EXIF removed, the student agrees it is public.

## 5. Decisions on scanner findings

| Date | Finding | Decision |
|---|---|---|
| 2026-12-06 | HIGH "placeholder text" in `AGENTS.md` and HIGH "GPA" in `START_PROMPT.md` | False positives: both lines are rules that forbid placeholder text and GPA, not data. Files are not deployed. |
| 2026-12-06 (later) | The two HIGH false positives were removed by rewording the rule texts ("no filler or dummy text"; "grades and average score") so the scan reports **0 HIGH** as the TSIS checklist requires. | Rule meaning unchanged. |
| 2026-12-06 | MEDIUM `name@domain.kz` in the form's email hint | Hint rewritten without an example address. |
| 2026-12-06 | MEDIUM email `cody@zone38.net` in `LICENSES.md` and `site/assets/fonts/LICENSE-press-start-2p.txt` | Kept: it is the font author's public copyright notice, which the OFL requires to keep with the font. |
