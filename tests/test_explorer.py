"""Checks for explorer.html and the screens it shows.

explorer.html embeds each palette's colour tokens and each typeface's font
tokens, scoped to .explorer-palette-<id> and .explorer-typeface-<id>, so its
overview cards can render every option at once (file:// pages cannot fetch the
CSS files). Run this file directly to regenerate that block after changing a
palette or typeface:

    uv run --with pytest python tests/test_explorer.py
"""

import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))

from gambol_css import ASSETS, declarations, strip_comments  # noqa: E402

EXPLORER_PATH = ASSETS / "explorer.html"
SCREENS = ASSETS / "screens"
PALETTES = ["teal-paper", "terracotta", "moss", "plum", "harbour", "coral"]
TYPEFACES = ["figtree", "fraunces", "recursive", "atkinson", "bricolage", "nunito"]
DEFINED = set(re.findall(r"\.(gambol-[\w-]+)", strip_comments((ASSETS / "components.css").read_text())))

GENERATED = re.compile(r'(<style id="explorer-generated">)(.*?)(\n\s*</style>)', re.DOTALL)


def generate() -> str:
    """Return the scoped palette and typeface token rules for explorer.html."""
    lines = [
        "      /* Generated from palettes/*.css and typefaces/*.css by",
        "         `uv run --with pytest python tests/test_explorer.py`. Do not edit by hand. */",
    ]
    for kind, ids in (("palette", PALETTES), ("typeface", TYPEFACES)):
        for option in ids:
            lines.append(f"      .explorer-{kind}-{option} {{")
            css = (ASSETS / f"{kind}s" / f"{option}.css").read_text()
            lines += [f"        {name}: {value};" for name, value in declarations(css).items()]
            lines.append("      }")
    return "".join(f"\n{line}" for line in lines)


# Page parsing --------------------------------------------------------------


class _Page(HTMLParser):
    def __init__(self, text: str):
        super().__init__()
        self.tags: list[tuple[str, dict]] = []
        self.styles: list[tuple[dict, str]] = []
        self._style: dict | None = None
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        self.tags.append((tag, attributes))
        if tag == "style":
            self._style = attributes

    def handle_data(self, data):
        if self._style is not None:
            self.styles.append((self._style, data))

    def handle_endtag(self, tag):
        if tag == "style":
            self._style = None

    def classes(self) -> set[str]:
        return {name for _, a in self.tags for name in (a.get("class") or "").split()}

    def stylesheets(self) -> list[dict]:
        return [a for tag, a in self.tags if tag == "link" and a.get("rel") == "stylesheet"]

    def style_text(self, *, generated: bool = True) -> str:
        return "\n".join(
            text for a, text in self.styles if generated or a.get("id") != "explorer-generated"
        )


EXPLORER_TEXT = EXPLORER_PATH.read_text()
EXPLORER = _Page(EXPLORER_TEXT)
SCREEN_FILES = sorted(SCREENS.glob("*.html"))
SCREEN_PAGES = {path.stem: _Page(path.read_text()) for path in SCREEN_FILES}
PREFIXES = {"jivedrive": "jd-", "prana": "pb-"}


def _screen_prefix(screen: str) -> str:
    return PREFIXES[screen.split("-", 1)[0]]


def _listed_screens() -> list[str]:
    data = re.search(
        r'<script type="application/json" id="explorer-screens">(.*?)</script>', EXPLORER_TEXT, re.DOTALL
    )
    assert data, "explorer.html has no explorer-screens list"
    return [screen["id"] for group in json.loads(data.group(1)) for screen in group["screens"]]


# Inline CSS rules. Colours and lengths come from tokens. The 48rem breakpoint
# is allowed everywhere; in explorer.html, px values are allowed only in
# --explorer-frame-* declarations, which give the logical sizes of the
# desktop (1280 x 800) and phone (390 x 844) frames the screens render in.
COLOUR = re.compile(
    r"#[0-9a-fA-F]{3,8}\b|(?<![\w-])(rgba?|hsla?|hwb|lab|lch|oklab|oklch|color|light-dark)\(", re.IGNORECASE
)
RAW_LENGTH = re.compile(r"(?<![\w.-])(-?\d*\.?\d+)(px|rem|em|ex|ch|cm|mm|in|pt|pc|q|lh|rlh)\b", re.IGNORECASE)
BREAKPOINT = re.compile(r"@media \((max|min)-width: 48rem\)")
FRAME_SIZE = re.compile(r"--explorer-frame-[\w-]+:\s*\d+px\s*;")


def _literals(css: str, *, frame_sizes: bool = False) -> list[str]:
    css = BREAKPOINT.sub("", strip_comments(css))
    if frame_sizes:
        css = FRAME_SIZE.sub("", css)
    found = [m.group() for m in COLOUR.finditer(css)]
    found += [m.group() for m in RAW_LENGTH.finditer(css) if float(m.group(1)) != 0]
    return found


def _style_attributes(page: _Page) -> str:
    return "\n".join(a["style"] for _, a in page.tags if a.get("style"))


# explorer.html -------------------------------------------------------------


def test_explorer_lists_every_screen():
    listed = _listed_screens()
    assert len(listed) == len(set(listed)), "screen listed twice"
    assert set(listed) == {path.stem for path in SCREEN_FILES}


def test_explorer_generated_tokens_match_option_files():
    match = GENERATED.search(EXPLORER_TEXT)
    assert match, "explorer.html has no explorer-generated style block"
    assert match.group(2) == generate(), "run `uv run --with pytest python tests/test_explorer.py` to regenerate"


def test_explorer_uses_only_defined_classes():
    own = set(re.findall(r"\.(explorer-[\w-]+)", EXPLORER.style_text()))
    for name in EXPLORER.classes():
        assert name in DEFINED or name in own, f"undefined class {name}"


def test_explorer_inline_css_uses_tokens():
    css = EXPLORER.style_text(generated=False) + _style_attributes(EXPLORER)
    assert not _literals(css, frame_sizes=True)


def test_explorer_icons_exist_in_sprite():
    symbols = set(re.findall(r'<symbol id="(lucide-[\w-]+)"', EXPLORER_TEXT))
    used = set(re.findall(r'href="#(lucide-[\w-]+)"', EXPLORER_TEXT))
    assert used <= symbols, sorted(used - symbols)


def test_explorer_page_setup():
    html = next(a for tag, a in EXPLORER.tags if tag == "html")
    assert html.get("lang") == "en-AU"
    assert "data-gambol-follower" not in html
    sheets = [a["href"] for a in EXPLORER.stylesheets()]
    assert sheets == [
        "tokens.css",
        "palettes/teal-paper.css",
        *(f"typefaces/{t}.css" for t in TYPEFACES),
        "typefaces/figtree.css",
        "components.css",
    ]
    ids = {a.get("id"): a["href"] for a in EXPLORER.stylesheets() if a.get("id")}
    assert ids == {"gambol-palette": "palettes/teal-paper.css", "gambol-typeface": "typefaces/figtree.css"}
    assert any(tag == "script" and a.get("src") == "switcher.js" for tag, a in EXPLORER.tags)
    assert any("data-gambol-switcher" in a for _, a in EXPLORER.tags)
    assert any(
        tag == "a" and a.get("href", "").startswith("preview.html") and "data-gambol-carry-hash" in a
        for tag, a in EXPLORER.tags
    )


# Screens -------------------------------------------------------------------

screens = pytest.mark.parametrize("screen", sorted(SCREEN_PAGES))


@screens
def test_screen_page_setup(screen):
    page = SCREEN_PAGES[screen]
    html = next(a for tag, a in page.tags if tag == "html")
    assert html.get("lang") == "en-AU"
    assert "data-gambol-follower" in html, "screens follow the explorer's hash"
    viewport = next(a["content"] for tag, a in page.tags if tag == "meta" and a.get("name") == "viewport")
    assert "viewport-fit=cover" in viewport


@screens
def test_screen_loads_stylesheets_in_order(screen):
    sheets = SCREEN_PAGES[screen].stylesheets()
    assert [a["href"] for a in sheets] == [
        "../tokens.css",
        "../palettes/teal-paper.css",
        "../typefaces/figtree.css",
        "../components.css",
    ]
    assert sheets[1].get("id") == "gambol-palette"
    assert sheets[2].get("id") == "gambol-typeface"
    assert any(tag == "script" and a.get("src") == "../switcher.js" for tag, a in SCREEN_PAGES[screen].tags)


@screens
def test_screen_uses_only_defined_classes(screen):
    page = SCREEN_PAGES[screen]
    prefix = _screen_prefix(screen)
    own = set(re.findall(rf"\.({prefix}[\w-]+)", page.style_text()))
    for name in page.classes():
        assert name in DEFINED or name in own, f"undefined class {name} (project classes start {prefix})"


@screens
def test_screen_inline_css_uses_tokens(screen):
    page = SCREEN_PAGES[screen]
    assert not _literals(page.style_text() + _style_attributes(page))


@screens
def test_screen_icons_exist_in_sprite(screen):
    text = (SCREENS / f"{screen}.html").read_text()
    symbols = set(re.findall(r'<symbol id="(lucide-[\w-]+)"', text))
    used = set(re.findall(r'href="#(lucide-[\w-]+)"', text))
    assert used <= symbols, sorted(used - symbols)


if __name__ == "__main__":
    text = EXPLORER_PATH.read_text()
    updated, count = GENERATED.subn(lambda m: m.group(1) + generate() + m.group(3), text)
    if count != 1:
        sys.exit("explorer.html needs exactly one <style id=\"explorer-generated\"> block")
    EXPLORER_PATH.write_text(updated)
    print("Regenerated the palette and typeface tokens in explorer.html")
