"""Checks for components.css, the density tokens, preview.html and the component docs."""

import re
from html.parser import HTMLParser

import pytest

from gambol_css import ASSETS, declarations, strip_comments, walk

REFERENCES = ASSETS.parent / "references"
COMPONENTS = strip_comments((ASSETS / "components.css").read_text())
TOKENS_CSS = strip_comments((ASSETS / "tokens.css").read_text())
PREVIEW = (ASSETS / "preview.html").read_text()
DOCS = (REFERENCES / "components.md").read_text() + (REFERENCES / "layouts.md").read_text()

ALLOWED_TOKENS = set(declarations(TOKENS_CSS))

PIECES = list(walk(COMPONENTS))
DECLARATIONS = [(text, ancestors) for kind, text, ancestors in PIECES if kind == "declaration"]
PRELUDES = [(text, ancestors) for kind, text, ancestors in PIECES if kind == "prelude"]


def _block(css: str, selector: str) -> dict[str, str]:
    """Return the custom properties declared in the first block for selector."""
    start = css.index(selector + " {") + len(selector) + 2
    return declarations(css[start : css.index("}", start)])


def _px(value: str) -> float:
    number = float(re.match(r"[\d.]+", value).group())
    return number * 16 if value.split("/*")[0].strip().endswith("rem") else number


# components.css ------------------------------------------------------------


def test_components_use_only_known_tokens():
    unknown = {
        name
        for name in re.findall(r"var\(\s*(--[\w-]+)", COMPONENTS)
        if name not in ALLOWED_TOKENS and not name.startswith("--gambol-")
    }
    assert not unknown, f"undefined tokens: {sorted(unknown)}"


def test_components_declare_only_local_properties():
    declared = set(re.findall(r"(?<![\w-])(--[\w-]+)\s*:", COMPONENTS))
    foreign = {name for name in declared if not name.startswith("--gambol-")}
    assert not foreign, f"components.css may only declare --gambol-*: {sorted(foreign)}"


NAMED_COLOURS = re.compile(
    r"(?<![\w-])(white|black|red|green|blue|gr[ae]y|orange|yellow|purple|pink|"
    r"silver|gold|navy|teal|maroon|olive|lime|aqua|fuchsia|brown)(?![\w-])",
    re.IGNORECASE,
)


def test_components_have_no_colour_literals():
    found = []
    for text, _ in DECLARATIONS:
        value = text.split(":", 1)[-1]
        if re.search(r"#[0-9a-fA-F]{3,8}\b", value):
            found.append(text)
        elif re.search(r"(?<![\w-])(rgba?|hsla?|hwb|lab|lch|oklab|oklch|color)\(", value):
            found.append(text)
        elif NAMED_COLOURS.search(value):
            found.append(text)
    assert not found, f"colour literals: {found}"


# Lengths and times must come from tokens. Zero is allowed. Viewport units
# (100dvh, 100vmax) are proportions of the screen, like percentages, and are
# allowed for full-height layouts and the phone popover scrim.
RAW_UNIT = re.compile(
    r"(?<![\w.-])(-?\d*\.?\d+)(px|rem|em|ex|ch|cm|mm|in|pt|pc|q|lh|rlh|cq[whib]|ms|s)\b",
    re.IGNORECASE,
)


def _raw_lengths(text: str) -> list[str]:
    return [m.group() for m in RAW_UNIT.finditer(text) if float(m.group(1)) != 0]


def test_components_have_no_raw_lengths():
    found = [text for text, _ in DECLARATIONS if _raw_lengths(text)]
    for prelude, _ in PRELUDES:
        raw = _raw_lengths(prelude)
        if prelude.startswith(("@media", "@container")) and raw == ["48rem"]:
            continue
        if raw:
            found.append(prelude)
    assert not found, f"raw lengths: {found}"


def test_media_queries_use_only_the_breakpoint():
    for prelude, _ in PRELUDES:
        if prelude.startswith(("@media", "@container")):
            widths = re.findall(r"\d*\.?\d+[a-z]+", prelude)
            assert set(widths) <= {"48rem"}, prelude


def test_hover_only_inside_hover_media():
    bad = [
        prelude
        for prelude, ancestors in PRELUDES
        if ":hover" in prelude
        and not any(a.startswith("@media") and "hover: hover" in a for a in ancestors)
    ]
    assert not bad, f":hover outside @media (hover: hover): {bad}"


def test_layers():
    top_level = {prelude for prelude, ancestors in PRELUDES if not ancestors}
    assert top_level == {"@layer gambol.base", "@layer gambol.components"}


def test_every_class_is_prefixed():
    for prelude, _ in PRELUDES:
        if prelude.startswith("@"):
            continue
        for name in re.findall(r"\.([a-zA-Z][\w-]*)", prelude):
            assert name.startswith("gambol-"), f"{name} in {prelude}"


def test_focus_ring_uses_tokens():
    assert "outline: var(--focus-width) solid var(--color-focus)" in COMPONENTS


def test_no_font_names():
    for text, _ in DECLARATIONS:
        if text.startswith("font-family"):
            assert re.fullmatch(r"font-family: var\(--font-(heading|body|mono)\)", text), text


def test_mono_text_applies_mono_variation():
    blocks = COMPONENTS.split("font-family: var(--font-mono);")[1:]
    assert blocks
    for rest in blocks:
        assert rest.lstrip().startswith("font-variation-settings: var(--font-variation-mono);")


# tokens.css ----------------------------------------------------------------

ROOT = _block(TOKENS_CSS, ":root")
TOUCH_MEDIA = _block(TOKENS_CSS, ':root:not([data-density="compact"])')
TOUCH_FORCED = _block(TOKENS_CSS, ':root[data-density="touch"]')


def test_touch_blocks_match():
    assert TOUCH_MEDIA == TOUCH_FORCED


def test_touch_blocks_only_redefine_existing_tokens():
    assert set(TOUCH_MEDIA) <= set(ROOT)


def test_touch_sizes():
    assert _px(TOUCH_MEDIA["--size-control"]) >= 44
    assert _px(TOUCH_MEDIA["--size-target"]) >= 44
    assert _px(TOUCH_MEDIA["--font-size-md"]) >= 16


@pytest.mark.parametrize("side", ["top", "right", "bottom", "left"])
def test_safe_areas_fall_back_to_zero(side):
    assert ROOT[f"--safe-{side}"] == f"env(safe-area-inset-{side}, 0px)"


# preview.html --------------------------------------------------------------


class _Collector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.classes: set[str] = set()
        self.attributes: list[tuple[str, dict]] = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        self.attributes.append((tag, attributes))
        self.classes.update((attributes.get("class") or "").split())


COLLECTOR = _Collector()
COLLECTOR.feed(PREVIEW)
DEFINED = set(re.findall(r"\.(gambol-[\w-]+)", COMPONENTS))
SHOWN = {name for name in COLLECTOR.classes if name.startswith("gambol-")}


def test_preview_uses_only_defined_classes():
    assert not SHOWN - DEFINED, f"undefined classes in preview: {sorted(SHOWN - DEFINED)}"


def test_preview_shows_every_class():
    assert not DEFINED - SHOWN, f"classes missing from preview: {sorted(DEFINED - SHOWN)}"


def test_preview_page_setup():
    html = next(a for tag, a in COLLECTOR.attributes if tag == "html")
    assert html.get("lang") == "en-AU"
    viewport = next(
        a["content"] for tag, a in COLLECTOR.attributes if tag == "meta" and a.get("name") == "viewport"
    )
    assert "viewport-fit=cover" in viewport
    assert "user-scalable" not in viewport and "maximum-scale" not in viewport
    sheets = [a["href"] for tag, a in COLLECTOR.attributes if tag == "link" and a.get("rel") == "stylesheet"]
    assert sheets == ["tokens.css", "components.css"]
    assert any("data-gambol-switcher" in a for _, a in COLLECTOR.attributes)
    assert any(
        tag == "a" and a.get("href", "").startswith("explorer.html") and "data-gambol-carry-hash" in a
        for tag, a in COLLECTOR.attributes
    )


def test_preview_icons_exist_in_sprite():
    symbols = set(re.findall(r'<symbol id="(lucide-[\w-]+)"', PREVIEW))
    used = set(re.findall(r'href="#(lucide-[\w-]+)"', PREVIEW))
    assert used <= symbols, sorted(used - symbols)


# Documentation -------------------------------------------------------------

DOCUMENTED = set(re.findall(r"(?<![\w-])(gambol-[a-z0-9]+(?:-[a-z0-9]+)*)", DOCS))


def test_docs_cover_every_class():
    assert not DEFINED - DOCUMENTED, f"undocumented classes: {sorted(DEFINED - DOCUMENTED)}"


def test_docs_mention_no_undefined_class():
    stray = DOCUMENTED - DEFINED
    assert not stray, f"docs mention undefined classes: {sorted(stray)}"
