"""Fullscreen letterbox follows the shown slide's background on screens that are not 16:9."""

from playwright.sync_api import expect

from test_editor_e2e import _starter, browser_factory as browser_factory

DARK = "rgb(18, 56, 71)"


def _bars(page):
    return page.evaluate(
        "[document.documentElement, document.body].map(e => getComputedStyle(e).backgroundColor)"
    )


def test_letterbox_takes_the_current_slide_background(tmp_path, browser_factory):
    source = _starter("consulting.html").replace(
        "</head>", '<style>.sf-slide[data-sf-slide="approach"]{background:#123847}</style></head>', 1
    )
    path = tmp_path / "letterbox.html"
    path.write_text(source)
    page = browser_factory(path, viewport={"width": 1920, "height": 1200})
    palette = page.evaluate("getComputedStyle(document.querySelector('[data-sf-slide=\"intro\"]')).backgroundColor")
    assert palette != DARK
    page.keyboard.press("f")
    page.wait_for_function("!!document.fullscreenElement")
    deck = page.locator("#sf-deck").bounding_box()
    assert deck["y"] > 50, "16:10 viewport must letterbox the 16:9 slide"
    assert _bars(page) == [palette, palette]
    page.keyboard.press("ArrowRight")
    expect(page.locator("#sf-slide-choice")).to_have_value("approach")
    assert _bars(page) == [DARK, DARK]
    page.keyboard.press("ArrowLeft")
    expect(page.locator("#sf-slide-choice")).to_have_value("intro")
    assert _bars(page) == [palette, palette]
    page.evaluate("document.exitFullscreen()")
    page.wait_for_function("!document.fullscreenElement")
    page.wait_for_function("document.body.dataset.sfRuntimeFullscreen === 'false'")
    html_bg, _ = _bars(page)
    assert html_bg != DARK or palette == DARK
