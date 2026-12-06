#!/usr/bin/env python3
"""Check the three-language (kk/ru/en) static site for completeness.

Usage: python3 check_i18n.py <site_root>
Exit code 1 if any ERROR was found.
Standard library only.
"""
import sys
import re
from pathlib import Path
from html.parser import HTMLParser

LANGS = ["kk", "ru", "en"]
KAZAKH_LETTERS = set("әғқңөұүһіӘҒҚҢӨҰҮҺІ")
SWITCHER_NAMES = {"Қазақша", "Русский", "English", "KZ", "RU", "EN", "ҚАЗ", "РУС", "ENG"}
MIN_SAME_TEXT = 40  # chars; identical blocks longer than this across languages are suspicious


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lang = None
        self.charset = False
        self.title = ""
        self.description = ""
        self.hreflangs = {}
        self.links = []
        self.texts = []
        self._in_title = False
        self._skip = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "meta":
            if a.get("charset", "").lower() == "utf-8":
                self.charset = True
            if "utf-8" in a.get("content", "").lower() and a.get("http-equiv", "").lower() == "content-type":
                self.charset = True
            if a.get("name", "").lower() == "description":
                self.description = a.get("content", "").strip()
        elif tag == "title":
            self._in_title = True
        elif tag == "link" and a.get("rel") == "alternate" and a.get("hreflang"):
            self.hreflangs[a["hreflang"]] = a.get("href", "")
        elif tag == "a" and a.get("href"):
            self.links.append(a["href"])
        if tag in ("script", "style", "code", "pre"):
            self._skip += 1

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        if tag in ("script", "style", "code", "pre") and self._skip:
            self._skip -= 1

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        elif not self._skip:
            t = " ".join(data.split())
            if t:
                self.texts.append(t)


def parse(path):
    p = PageParser()
    raw = path.read_bytes()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        return None, "file is not valid UTF-8"
    p.feed(text)
    p.raw = text
    return p, None


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    root = Path(sys.argv[1])
    errors, warnings = [], []

    sets = {}
    for lang in LANGS:
        d = root / lang
        if not d.is_dir():
            errors.append(f"missing language folder: {d}")
            sets[lang] = set()
            continue
        sets[lang] = {p.relative_to(d).as_posix() for p in d.rglob("*.html")}
    all_pages = set().union(*sets.values())
    for lang in LANGS:
        for missing in sorted(all_pages - sets[lang]):
            errors.append(f"[{lang}] page missing: {missing}")

    for page in sorted(all_pages):
        parsed = {}
        for lang in LANGS:
            f = root / lang / page
            if not f.exists():
                continue
            p, err = parse(f)
            loc = f"{lang}/{page}"
            if err:
                errors.append(f"{loc}: {err}")
                continue
            parsed[lang] = p
            if p.lang != lang:
                errors.append(f"{loc}: <html lang> is {p.lang!r}, expected {lang!r}")
            if not p.charset:
                errors.append(f"{loc}: missing <meta charset=\"UTF-8\">")
            if not p.title.strip():
                errors.append(f"{loc}: empty <title>")
            if not p.description:
                errors.append(f"{loc}: missing meta description")
            for other in LANGS:
                if other not in p.hreflangs:
                    warnings.append(f"{loc}: no hreflang alternate for {other}")
            # switcher: a link to the same page in each other language
            name = page.split("/")[-1]
            for other in LANGS:
                if other == lang:
                    continue
                ok = any(re.search(rf"(^|/){other}/(.*/)?{re.escape(name)}$", h.split("#")[0].split("?")[0])
                         or (name == "index.html" and re.search(rf"(^|/){other}/?$", h.split("#")[0]))
                         for h in p.links)
                if not ok:
                    errors.append(f"{loc}: language switcher has no link to {other}/{name}")
            if lang == "kk":
                body = " ".join(t for t in p.texts if t not in SWITCHER_NAMES)
                if not (set(body) & KAZAKH_LETTERS):
                    errors.append(f"{loc}: no Kazakh-specific letters found — is it really Kazakh?")
            if "REVIEW-KK" in p.raw:
                warnings.append(f"{loc}: contains REVIEW-KK markers (translation not yet reviewed)")
        # cross-language comparisons
        if len(parsed) >= 2:
            titles = {l: parsed[l].title.strip() for l in parsed}
            if len(set(titles.values())) < len(titles):
                errors.append(f"{page}: <title> is identical in some languages: {titles}")
            descs = {l: parsed[l].description for l in parsed}
            if len(set(descs.values())) < len(descs):
                errors.append(f"{page}: meta description identical in some languages")
            for a in parsed:
                for b in parsed:
                    if a >= b:
                        continue
                    same = set(t for t in parsed[a].texts if len(t) >= MIN_SAME_TEXT) & set(parsed[b].texts)
                    for t in sorted(same)[:5]:
                        msg = f"{page}: identical text in {a} and {b} (untranslated?): {t[:70]}..."
                        (errors if "en" in (a, b) else warnings).append(msg)

    for w in warnings:
        print("WARNING", w)
    for e in errors:
        print("ERROR  ", e)
    print(f"\nPages: {len(all_pages)} per language | errors: {len(errors)} | warnings: {len(warnings)}")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
