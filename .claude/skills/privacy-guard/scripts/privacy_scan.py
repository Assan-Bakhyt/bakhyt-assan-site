#!/usr/bin/env python3
"""Scan a project folder for private data, secrets and placeholder content.

Usage: python3 privacy_scan.py <root> [--allow-email a@b.c ...]
Exit code 1 if any HIGH finding.
"""
import re
import sys
from pathlib import Path

SKIP_DIRS = {".git", "node_modules", ".claude", "docs", "__pycache__", ".venv"}
TEXT_EXT = {".html", ".htm", ".css", ".js", ".json", ".md", ".txt", ".php", ".xml", ".svg", ".env", ".yml", ".yaml", ".htaccess", ""}

RULES = [
    ("HIGH", "phone number (KZ)", re.compile(r"(?:\+7|8)[\s\-\(]*7\d{2}[\s\-\)]*\d{3}[\s\-]*\d{2}[\s\-]*\d{2}")),
    ("HIGH", "12-digit number (IIN?)", re.compile(r"(?<!\d)\d{12}(?!\d)")),
    ("HIGH", "GPA / grade", re.compile(r"\bGPA\b|\b[0-4]\.\d{1,2}\s*/\s*4(\.0)?\b|оценк[аи]\s*[:\-]?\s*\d|бағас[ыі]", re.I)),
    ("HIGH", "secret / API key", re.compile(r"sk-[A-Za-z0-9_\-]{20,}|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{30,}|AIza[0-9A-Za-z_\-]{35}|-----BEGIN [A-Z ]*PRIVATE KEY-----|(?:password|passwd|api[_-]?key|secret|token)\s*[:=]\s*['\"][^'\"]{4,}", re.I)),
    ("HIGH", "placeholder text", re.compile(r"lorem ipsum|dolor sit amet|your name here|placeholder text|example\.com|John Doe|Иван Иванов", re.I)),
    ("MEDIUM", "street address", re.compile(r"\b(ул\.|улица|көшесі|мкр\.?|микрорайон|кв\.\s*\d|пр\.\s*[А-ЯЁ]|street|st\.\s|avenue|apt\.?\s*\d)", re.I)),
    ("MEDIUM", "TODO / FIXME / TBD", re.compile(r"\b(TODO|FIXME|TBD|XXX)\b")),
    ("MEDIUM", "exaggerated claim", re.compile(r"world[- ]class|rockstar|ninja|guru|expert in everything|10x|лучший в мире|эксперт во всём", re.I)),
]
EMAIL = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        sys.exit(2)
    root = Path(args[0])
    allow = set()
    if "--allow-email" in args:
        i = args.index("--allow-email")
        allow = {a.lower() for a in args[i + 1:] if not a.startswith("--")}

    findings = []
    for f in root.rglob("*"):
        if not f.is_file() or any(part in SKIP_DIRS for part in f.relative_to(root).parts):
            continue
        if f.name.startswith(".env"):
            findings.append(("HIGH", "env file committed", f, 0, f.name))
            continue
        if f.suffix.lower() not in TEXT_EXT and f.name != ".htaccess":
            continue
        try:
            lines = f.read_text(encoding="utf-8", errors="ignore").splitlines()
        except OSError:
            continue
        for n, line in enumerate(lines, 1):
            for level, label, rx in RULES:
                m = rx.search(line)
                if m:
                    findings.append((level, label, f, n, m.group(0)))
            for m in EMAIL.finditer(line):
                if m.group(0).lower() not in allow:
                    findings.append(("MEDIUM", "email not in allow-list", f, n, m.group(0)))

    findings.sort(key=lambda x: (x[0] != "HIGH", str(x[2]), x[3]))
    for level, label, f, n, snippet in findings:
        print(f"{level:6} {label:26} {f.relative_to(root)}:{n}  {snippet[:60]}")
    highs = sum(1 for x in findings if x[0] == "HIGH")
    print(f"\nHIGH: {highs} | MEDIUM: {len(findings) - highs}")
    sys.exit(1 if highs else 0)


if __name__ == "__main__":
    main()
