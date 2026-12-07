"""B returns and closes for the audience; English decks get English overlay text; F keeps edit mode."""
import re

import pytest
from playwright.sync_api import expect

from test_deep_dive import DETAIL, _current, _deck, _go, _overlay
from test_editor_e2e import _edit, browser_factory as browser_factory

pytestmark = pytest.mark.e2e


def _german_tagged(path):
    # The UI is English-only since 2.0.0; a deck tagged lang="de" must not bring back German controls.
    source = path.read_text(encoding='utf-8')
    assert '<html lang="en">' in source
    path.write_text(source.replace('<html lang="en">', '<html lang="de">', 1), encoding='utf-8')
    return path


def test_b_closes_the_overlay_and_the_hint_sits_bottom_right(tmp_path, browser_factory):
    page = browser_factory(_deck(tmp_path))
    _go(page, 'insights')
    page.locator('[data-sf-id="insights-panel-2"]').dblclick()
    overlay = _overlay(page)
    expect(overlay).to_be_visible()
    hint = overlay.locator('.sf-deep-dive-hint')
    expect(hint).to_have_text('BBack')
    stage = overlay.locator('.sf-deep-dive-stage').bounding_box()
    box = hint.bounding_box()
    assert box['y'] >= stage['y'] + stage['height'], 'below the slide'
    assert abs((box['x'] + box['width']) - (stage['x'] + stage['width'])) < 2, 'right-aligned with the slide'
    page.keyboard.press('b')
    expect(overlay).to_be_hidden()
    assert _current(page) == 'insights'
    page.locator('[data-sf-id="insights-panel-2"]').dblclick()
    expect(overlay).to_be_visible()
    hint.click()
    expect(overlay).to_be_hidden()


def test_overlay_speaks_english_whatever_the_deck_language(tmp_path, browser_factory):
    page = browser_factory(_german_tagged(_deck(tmp_path)))
    _go(page, 'insights')
    trigger = page.locator('[data-sf-id="insights-panel-2"]')
    expect(trigger).to_have_attribute('title', 'Double-click for details')
    trigger.dblclick()
    expect(page.get_by_role('dialog', name='Deep dive: Peaks in detail')).to_be_visible()
    close = page.get_by_role('button', name='Close deep dive', exact=True)
    expect(close).to_be_focused()
    expect(close).to_have_attribute('title', re.compile('B or Esc'))
    expect(_overlay(page).locator('.sf-deep-dive-hint')).to_have_text('BBack')
    page.keyboard.press('B')
    expect(_overlay(page)).to_be_hidden()


def test_b_returns_from_a_slide_link_and_the_chip_sits_bottom_right(tmp_path, browser_factory):
    page = browser_factory(_german_tagged(_deck(tmp_path)))
    _go(page, 'approach')
    page.evaluate("""() => { const a = document.querySelector('[data-sf-id="approach-detail-link"]');
      a.setAttribute('href', '#outlook'); }""")
    page.locator('[data-sf-id="approach-detail-link"]').click()
    assert _current(page) == 'outlook'
    chip = page.locator('#sf-return-jump')
    expect(chip).to_be_visible()
    expect(chip).to_contain_text('↩ Back to slide')
    expect(chip.locator('kbd')).to_have_text('B')
    deck = page.locator('#sf-deck').bounding_box()
    box = chip.bounding_box()
    assert box['x'] > deck['x'] + deck['width'] / 2, 'right half of the slide'
    assert box['y'] + box['height'] > deck['y'] + deck['height'] - 60, 'at the bottom'
    page.keyboard.press('b')
    assert _current(page) == 'approach'
    expect(chip).to_be_hidden()


def test_fullscreen_keeps_edit_mode(tmp_path, browser_factory):
    page = browser_factory(_deck(tmp_path))
    _edit(page)
    page.locator('#sf-deck').click(position={'x': 5, 'y': 5})
    page.keyboard.press('f')
    page.wait_for_function('!!document.fullscreenElement')
    expect(page.get_by_role('button', name='Done', exact=True)).to_be_visible()
    assert page.evaluate('document.body.dataset.sfRuntimeFullscreen') == 'false', 'editor layout, not audience view'
    page.keyboard.press('f')
    page.wait_for_function('!document.fullscreenElement')
    expect(page.get_by_role('button', name='Done', exact=True)).to_be_visible()
    page.get_by_role('button', name='Done', exact=True).click()
    page.keyboard.press('f')
    page.wait_for_function('!!document.fullscreenElement')
    assert page.evaluate('document.body.dataset.sfRuntimeFullscreen') == 'true', 'view mode still gives the audience view'
    page.evaluate('document.exitFullscreen()')
