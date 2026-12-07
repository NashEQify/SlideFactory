"""Authorship and license notices travel with every deck, including the share copy."""

import re

from playwright.sync_api import expect

from test_editor_e2e import PACKAGE, _download, _ready, browser_factory as browser_factory

REPO = "https://github.com/NashEQify/SlideFactory"
NOTICE = "/*! SlideFactory editor · Copyright 2026 git@griessing.com · Licensed under the Apache License 2.0 · " + REPO + " */"
STARTERS = ["consulting", "consulting-blank", "editorial", "editorial-blank", "mbb", "mbb-blank"]


def _notices(text):
    css = re.search(r'<style id="sf-editor-styles">(.*?)</style>', text, re.S).group(1)
    runtime = re.search(r'<script id="sf-runtime">(.*?)</script>', text, re.S).group(1)
    return css.startswith(NOTICE), runtime.startswith(NOTICE), (
        f'<meta name="generator" content="SlideFactory · {REPO}">' in text
        and '<meta name="copyright" content="git@griessing.com · Apache-2.0">' in text
        and '<meta name="author" content="git@griessing.com">' in text
    )


def test_every_starter_carries_the_notices():
    for name in STARTERS:
        assert _notices((PACKAGE / "assets" / f"{name}.html").read_text(encoding="utf-8")) == (True, True, True), name


def test_brand_links_the_repository_and_both_saves_keep_the_notices(tmp_path, browser_factory):
    page = browser_factory(_ready(tmp_path))
    brand = page.locator(".sf-toolbar a.sf-brand")
    expect(brand).to_have_attribute("href", REPO)
    expect(brand).to_have_attribute("rel", "noopener noreferrer")
    expect(brand).to_have_attribute("title", re.compile("© 2026 git@griessing.com · Apache License 2.0"))
    for choice, name in (("Working copy with notes", "working.html"), ("Shared copy without notes", "shared.html")):
        saved = _download(page, tmp_path / name, choice=choice)
        assert _notices(saved.read_text(encoding="utf-8")) == (True, True, True), choice


def test_return_chip_is_english_whatever_the_deck_language(tmp_path, browser_factory):
    # The UI is English-only since 2.0.0: html lang marks content, it no longer switches the chip.
    source = (PACKAGE / "assets" / "consulting.html").read_text(encoding="utf-8")
    first = re.search(r'data-sf-slide="([^"]+)"(?! data-sf-overview)', source).group(1)
    target = re.findall(r'data-sf-slide="([^"]+)"', source)[-1]
    link = f'<a class="sf-link" data-sf-id="qa-lang-link" data-sf-kind="text" data-sf-link="" href="#{target}" style="position:absolute;left:80px;top:800px;width:300px;height:50px">Backup</a></section>'
    start = source.index(f'data-sf-slide="{first}"')
    end = source.index("</section>", start)
    source = source[:end] + link + source[end + len("</section>"):]
    assert '<html lang="en">' in source
    for lang in ("en", "de"):
        text, tip = "↩ Back to slide", "Backspace"
        path = tmp_path / f"{lang}.html"
        path.write_text(source.replace('<html lang="en">', f'<html lang="{lang}">', 1), encoding="utf-8")
        page = browser_factory(path)
        page.locator('#sf-slide-choice').select_option(first)
        page.locator('[data-sf-id="qa-lang-link"]').click()
        chip = page.locator("#sf-return-jump button")
        expect(chip).to_be_visible()
        expect(chip).to_contain_text(text)
        expect(chip).to_have_attribute("title", re.compile(tip))
