#!/usr/bin/env python3
"""Automated browser tests for the TSIS #01 site (Playwright, Python).

Usage:
    python tests/run_tests.py [--axe path/to/axe.min.js] [--base https://live-url]

Without --base the script serves ./site on http://localhost:8790 itself.
--axe enables the accessibility test (axe-core is installed in a temp folder with
`npm install axe-core`, never committed). Results are printed and written to
docs/evidence/test-results.md. Each test is tied to acceptance criteria (AC) in
docs/requirements.md; see docs/tests.md and docs/traceability.md.
"""
import argparse
import hashlib
import re
import subprocess
import sys
import time
import traceback
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
LANGS = ["kk", "ru", "en"]
PAGES = ["index", "education", "portfolio", "life", "plans", "contact"]
RESULTS = []
CONTENT = {l: __import__("json").loads((ROOT / "content" / f"{l}.json").read_text(encoding="utf-8")) for l in LANGS}


def test(tc_id, title, covers):
    """Decorator that registers a test function with its ID and covered AC/NFR."""
    def wrap(fn):
        fn.meta = (tc_id, title, covers)
        TESTS.append(fn)
        return fn
    return wrap


TESTS = []


class Ctx:
    def __init__(self, browser, base, axe):
        self.browser, self.base, self.axe = browser, base, axe
        self.contexts = []   # closed after every test (DEF-06: leaked contexts crashed later tests)
        self.host_cookies = None

    def live(self):
        return self.base.startswith("https://")

    def pass_host_check(self):
        """DEF-10: InfinityFree's free-plan bot protection answers the first request of a new
        visitor with a JavaScript check page (status 200) that sets the cookie __test. Real
        browsers pass it once. For the live run we pass it once in a normal browser and give
        the cookie to every test context, so the tests see the site, not the host's check page
        (also for the no-JS and raw-request tests)."""
        if self.host_cookies is None:
            context = self.browser.new_context()
            page = context.new_page()
            page.goto(self.base + "/")
            for _ in range(30):
                if any(c["name"] == "__test" for c in context.cookies()):
                    break
                page.wait_for_timeout(500)
            self.host_cookies = context.cookies()
            context.close()
        return self.host_cookies

    def close_all(self):
        for c in self.contexts:
            c.close()
        self.contexts.clear()

    def page(self, path="", width=1280, height=800, js=True, reduced=False, scheme="dark"):
        context = self.browser.new_context(
            viewport={"width": width, "height": height}, java_script_enabled=js,
            reduced_motion="reduce" if reduced else "no-preference", color_scheme=scheme)
        self.contexts.append(context)
        if self.live():
            context.add_cookies(self.pass_host_check())
        page = context.new_page()
        page.errors = []
        page.on("pageerror", lambda e: page.errors.append(str(e)))
        page.on("console", lambda m: m.type == "error" and page.errors.append(m.text))
        if path is not None:
            page.goto(f"{self.base}/{path}")
        return page


def check(cond, message):
    if not cond:
        raise AssertionError(message)


# ------------------------------------------------------------------ tests

@test("TC-01", "Start menu: ↓ + Enter opens the Kazakh home page", "AC-03, FR-01")
def tc01(ctx):
    p = ctx.page("index.html")
    p.keyboard.press("ArrowDown")          # nothing focused → first item (Қазақша)
    check(p.evaluate("document.activeElement.textContent.trim()") == "Қазақша", "first item not focused")
    p.keyboard.press("Enter")
    p.wait_for_url("**/kk/index.html")
    check(p.evaluate("document.documentElement.lang") == "kk", "lang is not kk")


@test("TC-02", "Language switcher keeps the current page (ru/education → en/education)", "AC-04, FR-10")
def tc02(ctx):
    p = ctx.page("ru/education.html")
    p.click("[data-menu-open]")               # FR-17: languages live in the menu drawer
    p.click('.lang-switch a[hreflang="en"]')
    p.wait_for_url("**/en/education.html")
    check(p.evaluate("document.documentElement.lang") == "en", "lang is not en")
    check(p.locator('.lang-switch a[aria-current="true"]').get_attribute("hreflang") == "en", "current language not marked")


@test("TC-03", "Without JavaScript the start menu is three working links", "AC-05, NFR-03")
def tc03(ctx):
    p = ctx.page("index.html", js=False)
    hrefs = p.eval_on_selector_all(".start-menu a", "els => els.map(a => a.getAttribute('href'))")
    check(hrefs == ["kk/index.html", "ru/index.html", "en/index.html"], f"links: {hrefs}")
    p.click('.start-menu a[hreflang="ru"]')
    p.wait_for_url("**/ru/index.html")


@test("TC-04", "Title screen at 360×740: name, role and goal visible without scrolling (all languages)", "AC-01, FR-02")
def tc04(ctx):
    for lang in LANGS:
        p = ctx.page(f"{lang}/index.html", width=360, height=740)
        for sel in (".title-screen__name", ".title-screen__role", ".title-screen__intro"):
            box = p.locator(sel).bounding_box()
            check(box and box["y"] + box["height"] <= 740, f"{lang}: {sel} ends at {box and round(box['y'] + box['height'])} px")


@test("TC-05", "Floating resume: click/Space opens the dialog, Esc closes and returns focus", "AC-02, FR-11")
def tc05(ctx):
    p = ctx.page("en/index.html")
    p.click("[data-resume-open]")
    check(p.evaluate("document.getElementById('resume-dialog').open"), "dialog did not open on click")
    check(p.evaluate("document.getElementById('resume-dialog').contains(document.activeElement)"), "focus not inside dialog")
    p.keyboard.press("Escape")
    check(not p.evaluate("document.getElementById('resume-dialog').open"), "Esc did not close")
    check(p.evaluate("document.activeElement.hasAttribute('data-resume-open')"), "focus did not return to the resume")
    p.keyboard.press(" ")
    check(p.evaluate("document.getElementById('resume-dialog').open"), "Space did not open")
    p.click("[data-resume-close]")
    check(not p.evaluate("document.getElementById('resume-dialog').open"), "close button did not close")


@test("TC-06", "Navigation: all six pages open from the menu (two clicks); titles and descriptions translated", "AC-06, FR-10, FR-17, NFR-02")
def tc06(ctx):
    titles = {}
    for lang in LANGS:
        p = ctx.page(f"{lang}/index.html")
        for i, page in enumerate(PAGES):
            p.click("[data-menu-open]")
            p.locator(".hud__nav a").nth(i).click()
            p.wait_for_url(f"**/{lang}/{page}.html")
            check(p.locator(f'.hud__nav a[href="{page}.html"]').get_attribute("aria-current") == "page", f"{lang}/{page}: not marked current")
            desc = p.locator('meta[name="description"]').get_attribute("content")
            check(desc and len(desc) > 40, f"{lang}/{page}: description missing")
            titles.setdefault(page, set()).add(p.title())
    for page, t in titles.items():
        check(len(t) == 3, f"{page}: titles not different in 3 languages: {t}")


@test("TC-07", "Education shows school No. 12 (2024) and KBTU IS 3rd year; no grades anywhere", "AC-07, FR-03, NFR-04")
def tc07(ctx):
    p = ctx.page("en/education.html")
    text = p.inner_text("main")
    for needle in ("Secondary school No. 12", "Karaganda Region", "2024", "Information Systems", "3rd year"):
        check(needle in text, f"missing: {needle}")
    for lang in LANGS:
        for page in PAGES:
            body = ctx.page(f"{lang}/{page}.html").inner_text("body")
            for bad in ("GPA", "/4.0"):
                check(bad not in body, f"{lang}/{page}: contains {bad}")


@test("TC-08", "Inventory: 6 projects, each with name, description, stack and role; GitHub link present", "AC-08, FR-04, FR-05")
def tc08(ctx):
    for lang in LANGS:
        p = ctx.page(f"{lang}/portfolio.html")
        items = p.locator(".item")
        check(items.count() == 6, f"{lang}: {items.count()} projects")
        for i in range(6):
            it = items.nth(i)
            check(it.locator(".item__name").inner_text().strip() != "", f"{lang}: project {i} without name")
            labels = it.locator("dt").all_inner_texts()
            lb = CONTENT[lang]["portfolio"]["labels"]
            check(lb["role"] in labels and lb["stack"] in labels, f"{lang}: project {i} without role or stack: {labels}")
            check(all(t.strip() for t in it.locator("dd").all_inner_texts()), f"{lang}: project {i} has an empty value")
            check(it.locator(".item__kind").inner_text().strip() != "", f"{lang}: project {i} without team/solo")
        check(p.locator('a[href="https://github.com/Assan-Bakhyt"]').count() == 1, f"{lang}: GitHub link missing")
        check(p.locator(".slots").first.locator(".slot").count() == 8, f"{lang}: not 8 subjects")
        check("%" not in p.inner_text(".slots"), f"{lang}: percentage in subjects")


@test("TC-09", "Form: empty submit shows three errors in the page language, focus on the name field", "AC-09, FR-09")
def tc09(ctx):
    for lang in LANGS:
        p = ctx.page(f"{lang}/contact.html")
        p.click(".form button[type=submit]")
        errors = p.locator(".field__error:not([hidden])")
        check(errors.count() == 3, f"{lang}: {errors.count()} errors")
        check(p.evaluate("document.activeElement.id") == "f-name", f"{lang}: focus not on name")
        check(p.get_attribute("#f-name", "aria-invalid") == "true", f"{lang}: aria-invalid missing")
        expected = p.get_attribute("#f-name", "data-err-required")
        check(p.inner_text("#f-name-err") == expected, f"{lang}: wrong message")


@test("TC-10", "Form: email 'abc@' gives an email error only", "AC-10, FR-09")
def tc10(ctx):
    p = ctx.page("ru/contact.html")
    p.fill("#f-name", "Тест")
    p.fill("#f-email", "abc@")
    p.fill("#f-message", "Проверка формы связи")
    p.click(".form button[type=submit]")
    visible = p.eval_on_selector_all(".field__error:not([hidden])", "els => els.map(e => e.id)")
    check(visible == ["f-email-err"], f"visible errors: {visible}")
    check(p.inner_text("#f-email-err") == p.get_attribute("#f-email", "data-err-format"), "wrong email message")


@test("TC-11", "Form: valid data opens mailto, makes no network request, stores nothing", "AC-11, FR-09, NFR-04")
def tc11(ctx):
    p = ctx.page("en/contact.html")
    requests = []
    # Only requests that could carry form data count (images loaded by toasts do not).
    p.on("request", lambda r: (r.method != "GET" or r.resource_type in ("fetch", "xhr", "document"))
         and requests.append(r.url))
    p.fill("#f-name", "Test Visitor")
    p.fill("#f-email", "visitor@mail.kz")
    p.fill("#f-message", "Hello, this is a form test.")
    p.click(".form button[type=submit]")   # mailto: is handed to the OS, not fetched
    p.wait_for_timeout(500)
    check(p.locator(".field__error:not([hidden])").count() == 0, "errors shown for valid data")
    check(p.inner_text("[data-form-status]") == p.get_attribute("[data-contact-form]", "data-sent"), "status message missing")
    http = [u for u in requests if urlparse(u).scheme in ("http", "https")]
    check(not http, f"network requests after submit: {http}")
    check(p.evaluate("localStorage.length") == 0, "localStorage used")


@test("TC-12", "Privacy statement on the Save point page in all three languages", "AC-12, FR-08")
def tc12(ctx):
    words = {"kk": "cookie", "ru": "cookie", "en": "cookie"}
    for lang in LANGS:
        p = ctx.page(f"{lang}/contact.html")
        text = p.inner_text("#privacy")
        check(words[lang] in text and len(text) > 200, f"{lang}: privacy statement incomplete")
        check(p.locator('a[href^="tel:"]').count() == 0, f"{lang}: phone link present")
        check(p.locator('a[href="https://t.me/Sandew"]').count() == 1, f"{lang}: Telegram link missing")


@test("TC-13", "Achievement toast: appears on scroll, is announced politely, not repeated", "AC-13, FR-12")
def tc13(ctx):
    p = ctx.page("en/portfolio.html", height=700)
    p.wait_for_timeout(400)
    check(p.get_attribute("[data-toast-region]", "aria-live") == "polite", "region is not aria-live polite")
    first = p.locator(".toast").first
    first.wait_for(timeout=3000)
    check(first.inner_text().startswith("Achievement unlocked:"), f"text: {first.inner_text()}")
    p.wait_for_timeout(3300)
    p.reload()
    p.wait_for_timeout(800)
    check(p.locator(".toast").count() == 0, "toast repeated in the same visit")


@test("TC-14", "Timeline: 6 events in each language; > and < scroll it with the keyboard", "AC-14, FR-13")
def tc14(ctx):
    for lang in LANGS:
        p = ctx.page(f"{lang}/index.html", reduced=True)
        check(p.locator(".timeline__event").count() == 6, f"{lang}: not 6 events")
        check(p.locator(".timeline__event--future").count() == 1, f"{lang}: planned event not marked")
    prev, nxt = p.locator("[data-timeline-prev]"), p.locator("[data-timeline-next]")
    check(prev.is_disabled() and nxt.is_enabled(), "arrows: wrong state at the start")
    nxt.focus()
    p.keyboard.press("Enter")
    p.wait_for_timeout(200)
    left = p.evaluate("document.querySelector('[data-timeline-track]').scrollLeft")
    check(left > 0, "Enter on > did not scroll")
    check(prev.is_enabled(), "< still disabled after scrolling")
    prev.focus()
    p.keyboard.press("Enter")
    p.wait_for_timeout(200)
    check(p.evaluate("document.querySelector('[data-timeline-track]').scrollLeft") == 0, "< did not scroll back")


@test("TC-15", "Reduced motion: nothing animates and no toasts appear", "AC-15, NFR-03")
def tc15(ctx):
    for path in ("en/index.html", "ru/portfolio.html", "index.html"):
        p = ctx.page(path, reduced=True)
        p.mouse.wheel(0, 1500)
        p.wait_for_timeout(800)
        running = p.evaluate("document.getAnimations().length")
        check(running == 0, f"{path}: {running} animations running")
        check(p.locator(".toast").count() == 0, f"{path}: toast shown")


@test("TC-16", "GAME OVER page links to the home page in KK, RU and EN", "AC-16, FR-14")
def tc16(ctx):
    p = ctx.page("404.html")
    check(p.inner_text("h1") == "GAME OVER", "no GAME OVER heading")
    hrefs = p.eval_on_selector_all(".continue-list a", "els => els.map(a => a.getAttribute('href'))")
    check(hrefs == ["/kk/index.html", "/ru/index.html", "/en/index.html"], f"links: {hrefs}")


@test("TC-17", "No horizontal scrolling at 360, 768, 1280, 1920 px on all 20 pages", "AC-17, NFR-01")
def tc17(ctx):
    paths = ["index.html", "404.html"] + [f"{l}/{p}.html" for l in LANGS for p in PAGES]
    for w in (360, 768, 1280, 1920):
        p = ctx.page(None, width=w)
        for path in paths:
            p.goto(f"{ctx.base}/{path}")
            sw = p.evaluate("document.documentElement.scrollWidth")
            check(sw <= w, f"{path} @ {w}px: scrollWidth {sw}")


@test("TC-18", "No broken internal links or missing assets", "NFR-07, DoD")
def tc18(ctx):
    p = ctx.page(None)
    bad = []
    p.on("response", lambda r: r.status >= 400 and bad.append(f"{r.status} {r.url}"))
    seen = set()
    queue = ["index.html"] + [f"{l}/{pg}.html" for l in LANGS for pg in PAGES]
    for path in queue:
        p.goto(f"{ctx.base}/{path}")
        for href in p.eval_on_selector_all("a[href]", "els => els.map(a => a.href)"):
            u = urlparse(href)
            if u.scheme in ("http", "https") and href.startswith(ctx.base):
                seen.add(href.split("#")[0])
    for href in sorted(seen):
        r = p.request.get(href)
        if r.status >= 400:
            bad.append(f"{r.status} {href}")
    check(not bad, f"broken: {bad}")


@test("TC-19", "Privacy: no third-party requests and no cookies set by the site", "NFR-04, NFR-05")
def tc19(ctx):
    host = urlparse(ctx.base).netloc
    for path in ("index.html", "en/index.html", "kk/contact.html", "ru/portfolio.html"):
        p = ctx.page(None)
        other = []
        p.on("request", lambda r: urlparse(r.url).netloc not in (host, "") and other.append(r.url))
        p.goto(f"{ctx.base}/{path}")
        p.wait_for_timeout(300)
        check(not other, f"{path}: third-party requests {other}")
        own = [c for c in p.context.cookies() if not c["name"].startswith("__test")]
        check(not own, f"{path}: cookies {own}")


@test("TC-20", "Without JavaScript all content is readable; timeline scrolls, JS-only buttons hidden", "NFR-03")
def tc20(ctx):
    for lang in LANGS:
        p = ctx.page(f"{lang}/index.html", js=False)
        check(p.locator(".timeline__event").count() == 6, f"{lang}: timeline missing without JS")
        check(p.locator("[data-timeline-next]").is_hidden(), f"{lang}: arrows visible without JS")
        check(p.locator("[data-theme-toggle]").is_hidden(), f"{lang}: theme switch visible without JS")
        check(p.locator("[data-menu-open]").is_hidden(), f"{lang}: menu button visible without JS")
        check(p.locator(".hud__nav a").nth(5).is_visible(), f"{lang}: sections not in the header without JS")
        check(p.locator(".lang-switch a").nth(2).is_visible(), f"{lang}: languages not in the header without JS")
        overflow = p.evaluate("getComputedStyle(document.querySelector('[data-timeline-track]')).overflowX")
        check(overflow == "auto", f"{lang}: timeline cannot be scrolled without JS")
        check(p.locator(".title-screen__intro").is_visible(), f"{lang}: intro not visible")
        p.goto(f"{ctx.base}/{lang}/portfolio.html")
        check(p.locator(".item").count() == 6, f"{lang}: projects missing without JS")


@test("TC-21", "Accessibility: axe-core finds no serious or critical violations (dark and light theme)", "NFR-03, FR-15")
def tc21(ctx):
    if not ctx.axe:
        raise SkipTest("run with --axe path/to/axe.min.js")
    report = []
    paths = ["index.html", "404.html"] + [f"{l}/{p}.html" for l in LANGS for p in PAGES]
    for scheme, path in [(s, x) for s in ("dark", "light") for x in paths]:   # FR-15: both themes
        p = ctx.page(path, reduced=True, scheme=scheme)
        p.evaluate(Path(ctx.axe).read_text(encoding="utf-8"))
        res = p.evaluate("async () => (await axe.run(document, {resultTypes: ['violations']})).violations"
                         ".map(v => ({id: v.id, impact: v.impact, n: v.nodes.length}))")
        serious = [v for v in res if v["impact"] in ("serious", "critical")]
        if serious:
            report.append(f"{scheme} {path}: {serious}")
    check(not report, "; ".join(report))


@test("TC-29", "Theme: follows the system, the switch toggles it, the choice is kept on other pages", "AC-18, FR-15")
def tc29(ctx):
    p = ctx.page("en/index.html", scheme="light")
    theme = lambda: p.evaluate("document.documentElement.dataset.theme")
    check(theme() == "light", f"system light not followed: {theme()}")
    p.click("[data-menu-open]")               # FR-17: the switch lives in the menu drawer
    btn = p.locator("[data-theme-toggle]")
    check(btn.get_attribute("aria-label") == "Switch to dark theme", f"label: {btn.get_attribute('aria-label')}")
    btn.focus()
    p.keyboard.press("Enter")
    # DEF-07: the theme now changes inside a View Transition, i.e. one frame later.
    # DEF-10: polled from the test, because wait_for_function evaluates a string in the page,
    # which the live site's CSP (no 'unsafe-eval') rightly blocks.
    for _ in range(30):
        if theme() == "dark":
            break
        p.wait_for_timeout(100)
    p.wait_for_timeout(800)                  # let the 0.7 s circle finish before reading colours
    check(theme() == "dark", "switch did not change the theme")
    bg = p.evaluate("getComputedStyle(document.body).backgroundColor")
    check(bg == "rgb(13, 16, 48)", f"dark colours not applied: {bg}")
    p.goto(f"{ctx.base}/ru/contact.html")
    check(theme() == "dark", "choice not kept on another page")
    check(p.get_attribute("[data-theme-toggle]", "aria-label") == "Включить светлую тему", "label not translated")
    check(not p.errors, f"console errors: {p.errors}")


@test("TC-30", "Motion: background icons and resume keep moving after 2.5 s; reduced motion stops them", "AC-19, FR-16")
def tc30(ctx):
    p = ctx.page("ru/index.html")
    p.wait_for_timeout(2500)              # longer than one 2 s cycle: still moving
    running = p.evaluate("document.getAnimations().filter(a => a.playState === 'running').length")
    check(running >= 13, f"only {running} animations running after 2.5 s (12 icons + resume expected)")
    check(p.locator("[data-motion-toggle]").count() == 0, "pause button still present")
    check(not p.errors, f"console errors: {p.errors}")
    q = ctx.page("ru/index.html", reduced=True)
    q.wait_for_timeout(500)
    check(q.evaluate("document.getAnimations().length") == 0, "reduced motion: something still moves")


@test("TC-31", "Menu drawer: sections, languages and theme hidden until MENU; focus, Esc, backdrop, inert page", "AC-20, FR-17")
def tc31(ctx):
    for width in (1280, 360):
        p = ctx.page("kk/plans.html", width=width, height=740)
        btn = p.locator("[data-menu-open]")
        check(btn.is_visible(), f"{width}: menu button not visible")
        check(btn.inner_text().strip() == "Мәзір", f"{width}: button not translated: {btn.inner_text()}")
        check(not p.locator(".hud__nav a").first.is_visible(), f"{width}: sections visible before opening")
        check(not p.locator("[data-theme-toggle]").is_visible(), f"{width}: theme switch visible before opening")
        btn.click()
        p.wait_for_timeout(400)
        check(btn.get_attribute("aria-expanded") == "true", f"{width}: aria-expanded not true")
        check(p.evaluate("document.activeElement.getAttribute('aria-current')") == "page",
              f"{width}: focus not on the current section")
        check(p.locator(".lang-switch a").nth(2).is_visible(), f"{width}: languages not shown in the drawer")
        check(p.locator("[data-theme-toggle]").is_visible(), f"{width}: theme switch not shown in the drawer")
        check(p.evaluate("document.querySelector('main').inert"), f"{width}: page behind the drawer not inert")
        box = p.locator("[data-menu]").bounding_box()
        check(box["x"] + box["width"] <= width + 1 and box["x"] >= 0, f"{width}: drawer outside the screen {box}")
        p.keyboard.press("Escape")
        p.wait_for_timeout(400)
        check(btn.get_attribute("aria-expanded") == "false", f"{width}: Esc did not close")
        check(p.evaluate("document.activeElement.hasAttribute('data-menu-open')"), f"{width}: focus not returned")
        btn.click()
        p.wait_for_timeout(400)
        p.mouse.click(5, 400)                 # the dimmed page on the left = backdrop
        p.wait_for_timeout(400)
        check(btn.get_attribute("aria-expanded") == "false", f"{width}: backdrop click did not close")
        check(not p.errors, f"{width}: console errors: {p.errors}")


@test("TC-32", "Re-upload safe: every link to our CSS, JS and images carries ?v=<hash> of the current file", "DEF-08, NFR-07")
def tc32(ctx):
    site = ROOT / "site"
    wrong = []
    pages = sorted(site.rglob("*.html"))
    for page in pages:
        html = page.read_text(encoding="utf-8")
        for attr, ref, version in re.findall(r'(src|href)="((?:\.\./|/)?assets/[^"?#]+)(?:\?v=([0-9a-f]+))?"', html):
            file = site / ref.lstrip("/") if ref.startswith("/") else (page.parent / ref).resolve()
            expected = hashlib.md5(file.read_bytes()).hexdigest()[:8]
            if version != expected:
                wrong.append(f"{page.relative_to(site).as_posix()}: {ref} v={version or 'none'}")
    check(len(pages) == 20, f"expected 20 pages, found {len(pages)}")
    check(not wrong, f"{len(wrong)} links without the current version: {wrong[:5]}")


@test("TC-22", "Browsers: title screen and resume dialog work in Firefox and WebKit", "NFR-02, browsers")
def tc22(ctx):
    for engine in ("firefox", "webkit"):
        b = getattr(ctx.pw, engine).launch()
        try:
            page = b.new_page()
            errors = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.goto(f"{ctx.base}/en/index.html")
            page.click("[data-resume-open]")
            check(page.evaluate("document.getElementById('resume-dialog').open"), f"{engine}: dialog did not open")
            page.keyboard.press("Escape")
            check(not errors, f"{engine}: JS errors {errors}")
        finally:
            b.close()


class SkipTest(Exception):
    pass


# ---- Deployed-site tests (review R-04): only meaningful against the live HTTPS host ----

def live_only(ctx):
    if not ctx.base.startswith("https://"):
        raise SkipTest("live-only: run with --base https://<live-url>")


@test("TC-23", "Live: http:// redirects to https:// (301)", "NFR-05")
def tc23(ctx):
    live_only(ctx)
    p = ctx.page(None)
    r = p.request.get(ctx.base.replace("https://", "http://", 1) + "/en/index.html", max_redirects=0)
    check(r.status in (301, 302, 308), f"status {r.status}")
    check(r.headers.get("location", "").startswith("https://"), f"location {r.headers.get('location')}")


@test("TC-25", "Live: unknown URL answers 404 with the GAME OVER page", "AC-16, FR-14")
def tc25(ctx):
    live_only(ctx)
    p = ctx.page(None)
    r = p.goto(f"{ctx.base}/no-such-page-404-check")
    check(r.status == 404, f"status {r.status}")
    check("GAME OVER" in p.inner_text("body"), "GAME OVER page not shown")


@test("TC-28", "Live: security headers present (CSP, nosniff, Referrer-Policy)", "NFR-05")
def tc28(ctx):
    live_only(ctx)
    p = ctx.page(None)
    h = p.request.get(f"{ctx.base}/en/index.html").headers
    for name in ("content-security-policy", "x-content-type-options", "referrer-policy"):
        check(name in h, f"missing header {name}")


# ------------------------------------------------------------------ runner

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--axe")
    ap.add_argument("--base")
    ap.add_argument("--only", nargs="*")
    args = ap.parse_args()
    server = None
    base = args.base
    if not base:
        server = subprocess.Popen([sys.executable, "-m", "http.server", "8790", "--directory", str(ROOT / "site")],
                                  stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(1.2)
        base = "http://localhost:8790"
    passed = failed = skipped = 0
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            ctx = Ctx(browser, base.rstrip("/"), args.axe)
            ctx.pw = pw
            for fn in TESTS:
                tc_id, title, covers = fn.meta
                if args.only and tc_id not in args.only:
                    continue
                try:
                    fn(ctx)
                    result, note = "PASS", ""
                    passed += 1
                except SkipTest as s:
                    result, note = "SKIP", str(s)
                    skipped += 1
                except Exception as ex:  # noqa: BLE001 — report any failure
                    result = "FAIL"
                    note = str(ex) if isinstance(ex, AssertionError) else traceback.format_exc(limit=1)
                    failed += 1
                ctx.close_all()
                RESULTS.append((tc_id, title, covers, result, note.replace("\n", " ")[:300]))
                print(f"{result:4} {tc_id} {title}" + (f" — {note[:200]}" if note else ""))
            browser.close()
    finally:
        if server:
            server.terminate()
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    lines = [f"# Automated test results — {stamp} (Asia/Almaty)", "",
             f"Target: `{base}` · Runner: `python tests/run_tests.py` · Chromium (TC-22: Firefox, WebKit)", "",
             f"**{passed} passed · {failed} failed · {skipped} skipped**", "",
             "| Test | Title | Covers | Result | Note |", "|---|---|---|---|---|"]
    lines += [f"| {a} | {b} | {c} | {d} | {e.replace('|', '/')} |" for a, b, c, d, e in RESULTS]
    out = ROOT / "docs" / "evidence" / ("test-results-live.md" if args.base else "test-results.md")
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\n{passed} passed, {failed} failed, {skipped} skipped → {out.relative_to(ROOT)}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
