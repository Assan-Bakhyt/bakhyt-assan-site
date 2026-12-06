#!/usr/bin/env python3
"""Build the TSIS #01 submission package from the Markdown in docs/ (no hand-made copies).

Usage:
    python tools/make_submission.py [--url https://<live-url>]

Writes release/submission/ (git-ignored):
    01_Report.pdf        requirements, backlog, ethics, design, diagrams, traceability,
                         test / launch evidence, reflection (docs/reflection.md)
    02_Source.txt        public repository link + commit
    03_AI_Evidence.pdf   AI log (prompts, results, evaluation) + review + full transcript
    04_Demo.txt          URL, final commit, tools, credentials, known limitations
    email.txt            subject and body of the submission email

Parts only the student can write (reflection, live URL) are never invented: if they are
missing, a red "MISSING" box is printed in the PDF and listed at the end of the run.
Needs: mistune (Markdown -> HTML) and Playwright Chromium (HTML -> PDF).
"""
import html
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

import mistune
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
OUT = ROOT / "release" / "submission"
REPO = "https://github.com/Assan-Bakhyt/bakhyt-assan-site"
AUTHOR = "Bakhyt Assan"
COURSE = "CSCI2208 Software Engineering · KBTU · TSIS #01"
TOOLS = "Claude Code (VS Code extension), model Claude Opus 5.5 (claude-opus-5-5)"
missing = []                      # things the student still has to provide

md = mistune.create_markdown(plugins=["table", "strikethrough", "url"], escape=False)


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True).stdout.strip()


def doc(name, title=None):
    """One docs/ file as an HTML section; its first heading becomes the section title."""
    text = (DOCS / name).read_text(encoding="utf-8")
    body = md(text)
    if title:
        body = re.sub(r"<h1>.*?</h1>", f"<h1>{html.escape(title)}</h1>", body, count=1, flags=re.S)
    return f'<section class="part">{body}<p class="src">Source: <code>docs/{name}</code></p></section>'


def missing_box(what):
    missing.append(what)
    return f'<div class="missing">MISSING — {html.escape(what)}</div>'


def figure(path, caption, cls=""):
    return (f'<figure class="{cls}"><img src="{path.resolve().as_uri()}" alt="">'
            f'<figcaption>{html.escape(caption)}</figcaption></figure>')


def page(title, sections):
    fonts = (ROOT / "site/assets/css/fonts.css").resolve().as_uri()
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{html.escape(title)}</title>
<link rel="stylesheet" href="{fonts}"><style>
@page {{ size: A4; margin: 16mm 15mm 18mm; }}
body {{ font: 10pt/1.45 "IBM Plex Sans", Arial, sans-serif; color: #14183d; }}
h1 {{ font-size: 18pt; color: #2b2f7a; break-before: page; margin: 0 0 8pt; }}
section.part:first-of-type h1, .cover h1 {{ break-before: auto; }}
h2 {{ font-size: 13pt; color: #2b2f7a; margin: 14pt 0 6pt; break-after: avoid; }}
h3 {{ font-size: 11pt; margin: 10pt 0 4pt; break-after: avoid; }}
table {{ border-collapse: collapse; width: 100%; font-size: 8pt; margin: 6pt 0; }}
th, td {{ border: 0.5pt solid #9aa0d8; padding: 3pt 4pt; vertical-align: top; text-align: left;
          overflow-wrap: anywhere; }}
th {{ background: #eceefc; }}
tr {{ break-inside: avoid; }}
code {{ font-family: "IBM Plex Mono", Consolas, monospace; font-size: 8.5pt; }}
pre {{ background: #f4f5fc; border: 0.5pt solid #c9ccf0; padding: 6pt; white-space: pre-wrap;
       overflow-wrap: anywhere; font-size: 8pt; }}
pre code {{ font-size: 8pt; }}
figure {{ margin: 8pt 0; break-inside: avoid; }}
figure img {{ max-width: 100%; max-height: 120mm; border: 0.5pt solid #9aa0d8; }}
figure.phone img {{ max-height: 150mm; }}
figure.diagram img {{ border: 0; max-height: 200mm; }}
figcaption {{ font-size: 8.5pt; color: #4a4f86; }}
.grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 6pt; }}
.cover {{ padding-top: 40mm; }}
.cover h1 {{ font-size: 24pt; }}
.cover table {{ font-size: 10pt; width: auto; }}
.src {{ font-size: 7.5pt; color: #6a6fa0; }}
.missing {{ border: 2pt solid #c62828; color: #c62828; padding: 8pt; font-weight: 700; margin: 8pt 0; }}
.toc li {{ margin: 2pt 0; }}
hr {{ border: 0; border-top: 0.5pt solid #c9ccf0; }}
</style></head><body>{''.join(sections)}</body></html>"""


def cover(title, url, commit, items):
    url_cell = html.escape(url) if url else missing_box("public HTTPS URL (run with --url)")
    toc = "".join(f"<li>{html.escape(i)}</li>" for i in items)
    return f"""<section class="cover"><h1>{html.escape(title)}</h1>
<p><strong>{AUTHOR}</strong> · {COURSE}</p>
<table>
<tr><th>Public URL</th><td>{url_cell}</td></tr>
<tr><th>Repository</th><td>{REPO}</td></tr>
<tr><th>Commit</th><td><code>{commit}</code> (tag v1.0 if set)</td></tr>
<tr><th>AI tools</th><td>{TOOLS}</td></tr>
<tr><th>Date</th><td>{date.today().isoformat()}</td></tr>
</table>
<h2>Contents</h2><ol class="toc">{toc}</ol></section>"""


def report(url, commit):
    ev = DOCS / "evidence"
    final = sorted((ev / "final").glob("*.png"))
    deployed = sorted((ev / "deployed").glob("*.png")) if (ev / "deployed").exists() else []
    shots = "".join(figure(p, p.stem.replace("_", " · "), "phone" if "_360_" in p.name else "") for p in final)
    diagrams = "".join(figure(DOCS / "diagrams" / f"{n}.svg", f"{cap} — source docs/diagrams/{n}.mmd (Mermaid)", "diagram")
                       for n, cap in [("sitemap", "Sitemap"), ("components", "Component diagram"),
                                      ("language-switch", "Sequence diagram: language switch")])
    wire = "".join(doc(f"wireframes/{n}.md") for n in ("home", "inner-page"))
    launch = doc("launch.md", "8. Launch") + (
        f'<section><h2>Screenshots of the deployed site</h2><div class="grid">'
        + "".join(figure(p, p.stem) for p in deployed) + "</div></section>" if deployed else
        missing_box("screenshots of the deployed site in docs/evidence/deployed/"))
    refl = DOCS / "reflection.md"
    if refl.exists() and "TO BE WRITTEN" not in refl.read_text(encoding="utf-8"):
        words = len(re.findall(r"\w+", re.sub(r"^#.*$", "", refl.read_text(encoding="utf-8"), flags=re.M)))
        if not 400 <= words <= 600:
            missing.append(f"reflection has {words} words (400–600 required)")
        reflection = doc("reflection.md", "10. Reflection")
    else:
        reflection = '<section class="part"><h1>10. Reflection (written by the student)</h1>' + \
            missing_box("reflection, 400–600 words, written by the student in docs/reflection.md") + "</section>"
    items = ["Requirements, user stories, backlog, changes", "Content inventory", "Privacy and ethics",
             "Design and architecture (+ design direction)", "Diagrams and wireframes",
             "Implementation evidence (first prompt, first version, final screens)",
             "Tests, traceability, defects, security, user test", "Launch", "Agentic review",
             "Reflection", "Appendix: licences, glossary"]
    parts = [cover("TSIS #01 — Report: Vibe-Coded Personal Website", url, commit, items),
             doc("requirements.md", "1. Requirements, user stories, backlog"),
             doc("content-inventory.md", "2. Content inventory"),
             doc("privacy-ethics.md", "3. Privacy and ethics"),
             doc("design.md", "4. Design and architecture"),
             doc("design-direction.md", "4b. Design direction (visual concept, iterations)"),
             f'<section class="part"><h1>5. Diagrams and wireframes</h1>{diagrams}</section>', wire,
             doc("initial-prompt.md", "6. Implementation evidence: first prompt"),
             '<section><h2>First working version</h2>' + figure(ev / "first-version.png", "docs/evidence/first-version.png") + "</section>",
             f'<section><h2>Final version (local build, {commit})</h2><div class="grid">{shots}</div></section>',
             doc("tests.md", "7. Tests"), doc("traceability.md", "7b. Traceability"),
             doc("evidence/test-results.md", "7c. Automated test run"),
             doc("defects.md", "7d. Defect log"), doc("security.md", "7e. Security review"),
             doc("user-test.md", "7f. Manual user test"),
             launch, doc("agentic-review.md", "9. Agentic review"), reflection,
             f'<section class="part">{md((ROOT / "LICENSES.md").read_text(encoding="utf-8"))}'
             '<p class="src">Source: <code>LICENSES.md</code></p></section>',
             doc("glossary.md", "Appendix B. Glossary (KK / RU / EN terms)")]
    if "To be written" in (DOCS / "user-test.md").read_text(encoding="utf-8") or \
            "to be done by the student" in (DOCS / "user-test.md").read_text(encoding="utf-8"):
        missing.append("manual user test with another person (docs/user-test.md)")
    return page("TSIS #01 Report — " + AUTHOR, parts)


def ai_evidence(url, commit):
    log = (DOCS / "ai-log.md").read_text(encoding="utf-8")
    open_evals = log.count("_To be written by the student._") + log.count("To be filled in by the student")
    if open_evals:
        missing.append(f"student evaluation in {open_evals} AI log entries (docs/ai-log.md)")
    items = ["AI evidence log (tool, model, date, exact prompt, result, problems, changes, verification, evaluation)",
             "Exact initial prompt", "Agentic review", "Full transcript of the Claude Code session"]
    parts = [cover("TSIS #01 — AI Evidence", url, commit, items),
             doc("ai-log.md", "1. AI evidence log"),
             doc("initial-prompt.md", "2. Exact initial prompt"),
             doc("agentic-review.md", "3. Agentic review"),
             doc("ai-transcripts/session-2026-12-06.md", "4. Full transcript (Claude Code session, 2026-12-06)")]
    return page("TSIS #01 AI Evidence — " + AUTHOR, parts)


def pdf(html_text, name, browser):
    tmp = OUT / (name + ".html")
    tmp.write_text(html_text, encoding="utf-8")
    pg = browser.new_page()
    pg.goto(tmp.as_uri())
    pg.wait_for_timeout(500)                 # fonts and images
    footer = (f'<div style="font:7pt Arial;color:#666;width:100%;padding:0 15mm;display:flex;justify-content:space-between">'
              f'<span>{AUTHOR} · TSIS #01 · {name}</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>')
    pg.pdf(path=str(OUT / (name + ".pdf")), format="A4", print_background=True, display_header_footer=True,
           header_template="<div></div>", footer_template=footer,
           margin={"top": "16mm", "bottom": "18mm", "left": "15mm", "right": "15mm"})
    pg.close()
    tmp.unlink()


def texts(url, commit):
    u = url or "https://… (MISSING: public URL)"
    (OUT / "02_Source.txt").write_text(
        f"Public repository: {REPO}\nFinal commit: {commit} (tag v1.0)\n"
        "Contents: site code (site/), generator (tools/), README.md, AGENTS.md, diagram sources\n"
        "(docs/diagrams/*.mmd), licences (LICENSES.md), tests (tests/), docs (docs/).\n", encoding="utf-8")
    (OUT / "04_Demo.txt").write_text(
        f"""Public URL: {u}
Final commit: {commit}  (tag v1.0)
Repository: {REPO}
Launch date: 2026-12-06
Vibe-coding platform / AI tools: {TOOLS}
Test credentials: not applicable (no login, no accounts on the site)
Languages: Kazakh /kk/, Russian /ru/, English /en/ (start menu at /)

Known limitations:
- Hosting: InfinityFree free plan. Its bot protection answers a new visitor with a
  JavaScript check (cookie __test, reload with ?i=1), so on this host the site needs
  JavaScript on the first visit (it works without JS locally) and tools like curl get no
  answer. No HTTP/2 or compression on the free plan.
- Performance: Lighthouse mobile Performance 76 on /ru/ (target 90 not met, DEF-11);
  LCP 2.2 s, page weight 291 KiB, Accessibility 100.
- Contact form: no server-side sending (PHP mail is unreliable on the free plan); it checks
  the fields and opens the visitor's own email app (mailto:). Nothing is stored.
- Background icons and the resume move all the time; there is no on-page pause button
  (WCAG 2.2.2, student decision); the system "reduce motion" setting stops all motion.
- Without JavaScript the site stays in the dark theme and the menu is shown in the header.
- Page transitions use View Transitions and work only in browsers that support them.
""", encoding="utf-8")
    (OUT / "email.txt").write_text(
        f"""To: kibo.kz.contact.01@gmail.com   (no copy to anyone)
Subject: Software Engineering - TSIS #01 - Assan Bakhyt

Hello,

I am submitting TSIS #01 (CSCI2208 Software Engineering) — my vibe-coded personal website.

1. Report: 01_Report.pdf (attached)
2. Source: {REPO}
3. AI evidence: 03_AI_Evidence.pdf (attached)
4. Demo: 04_Demo.txt (attached) — public site: {u}

AI tools: {TOOLS}.
Final commit: {commit} (tag v1.0).

Best regards,
Bakhyt Assan
Information Systems, 3rd year, KBTU
""", encoding="utf-8")


def main():
    url = sys.argv[sys.argv.index("--url") + 1].rstrip("/") if "--url" in sys.argv else ""
    if not url:
        missing.append("public HTTPS URL (python tools/make_submission.py --url https://...)")
    commit = git("rev-parse", "--short", "HEAD")
    if git("status", "--porcelain"):
        missing.append("uncommitted changes: commit first so the commit id is final")
    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pdf(report(url, commit), "01_Report", b)
        pdf(ai_evidence(url, commit), "03_AI_Evidence", b)
        b.close()
    texts(url, commit)
    for f in sorted(OUT.iterdir()):
        print(f"{f.relative_to(ROOT)}  {f.stat().st_size // 1024} KB")
    if missing:
        print("\nSTILL MISSING (student):")
        for m in dict.fromkeys(missing):
            print(" -", m)


if __name__ == "__main__":
    main()
