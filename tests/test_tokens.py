"""Checks for the colour and font tokens in tokens.css and the fonts it loads."""

import itertools
import math
import re

import pytest

from gambol_css import ASSETS, contrast_ratio, declarations, oklab, strip_comments, walk

TOKENS_CSS = strip_comments((ASSETS / "tokens.css").read_text(encoding="utf-8"))
TOKENS = declarations(TOKENS_CSS)
THEMES = ["light", "dark"]

COLOUR_TOKENS = {
    f"--color-{name}"
    for name in """
    canvas surface surface-subtle surface-hover surface-active surface-selected
    surface-selected-strong overlay inverse-surface inverse-text
    border border-control border-control-hover
    text text-muted text-disabled
    accent accent-hover accent-active accent-text accent-subtle text-on-accent
    focus highlight highlight-text flag
    success-text success-subtle success-border
    warning-text warning-subtle warning-border
    danger-text danger-subtle danger-border
    info-text info-subtle info-border
    success text-on-success warning text-on-warning
    danger danger-hover text-on-danger backdrop
    category-1 category-2 category-3 category-4
    category-5 category-6 category-7 category-8
    """.split()
}

FONT_TOKENS = {
    "--font-heading",
    "--font-body",
    "--font-mono",
    "--font-weight-regular",
    "--font-weight-medium",
    "--font-weight-semibold",
    "--font-weight-heading",
    "--letter-spacing-heading",
    "--letter-spacing-caps",
    "--font-variation-heading",
    "--font-variation-body",
    "--font-variation-mono",
}


def _pairs(foregrounds, backgrounds, minimum):
    return [(f, b, minimum) for f in foregrounds for b in backgrounds]


# The pairs documented in references/colour.md.
CONTRAST_PAIRS = [
    *_pairs(
        ["text"],
        "canvas surface surface-subtle surface-hover surface-active surface-selected "
        "surface-selected-strong overlay accent-subtle".split(),
        4.5,
    ),
    *_pairs(
        ["text-muted"],
        "canvas surface surface-subtle surface-hover surface-selected overlay".split(),
        4.5,
    ),
    *_pairs(["accent-text"], "canvas surface surface-subtle overlay accent-subtle".split(), 4.5),
    *_pairs(["text-on-accent"], ["accent", "accent-hover", "accent-active"], 4.5),
    *_pairs(["text-on-danger"], ["danger", "danger-hover"], 4.5),
    *_pairs(["text-on-warning"], ["warning"], 4.5),
    *_pairs(["text-on-success"], ["success"], 4.5),
    *(
        pair
        for status in ("success", "warning", "danger", "info")
        for pair in _pairs([f"{status}-text"], [f"{status}-subtle", "surface", "overlay"], 4.5)
    ),
    *_pairs(["highlight-text"], ["highlight"], 4.5),
    *_pairs(["inverse-text"], ["inverse-surface"], 4.5),
    *_pairs(
        ["border-control", "border-control-hover"],
        "canvas surface surface-subtle overlay".split(),
        3.0,
    ),
    *_pairs(["focus"], "canvas surface surface-subtle overlay surface-selected".split(), 3.0),
    *_pairs(["accent"], "canvas surface overlay".split(), 3.0),
    *_pairs(["danger"], ["surface"], 3.0),
    *_pairs(["flag"], "canvas surface surface-selected".split(), 3.0),
    *_pairs(
        [f"category-{n}" for n in range(1, 9)],
        "canvas surface surface-subtle".split(),
        3.0,
    ),
]

# Minimum Euclidean distance in OKLab between any two category colours of one
# theme. OKLab is perceptually uniform, and a just-noticeable difference is
# about 0.02, so 0.07 keeps every pair clearly distinguishable as small swatches.
MIN_CATEGORY_DISTANCE = 0.07

LIGHT_DARK = re.compile(r"light-dark\((#[0-9a-f]{6}), (#[0-9a-f]{6})\)")
FONT_FACE = re.compile(r"@font-face\s*\{([^{}]*)\}")
URL = re.compile(r"""url\(\s*["']?([^"')]+)["']?\s*\)""")
FONTS = ASSETS / "fonts"


def _colours(theme: str) -> dict[str, str]:
    """Return token name (without --color-) to hex for one theme."""
    index = THEMES.index(theme) + 1
    return {
        name.removeprefix("--color-"): LIGHT_DARK.fullmatch(TOKENS[name]).group(index)
        for name in COLOUR_TOKENS
    }


def _font_urls() -> list[str]:
    return [url for face in FONT_FACE.findall(TOKENS_CSS) for url in URL.findall(face)]


# Colour --------------------------------------------------------------------


def test_contrast_function_matches_known_values():
    assert contrast_ratio("#000000", "#ffffff") == pytest.approx(21.0)
    assert contrast_ratio("#ffffff", "#000000") == pytest.approx(21.0)
    assert contrast_ratio("#767676", "#ffffff") == pytest.approx(4.54, abs=0.01)
    assert contrast_ratio("#777777", "#ffffff") < 4.5
    assert contrast_ratio("#abcdef", "#abcdef") == pytest.approx(1.0)


def test_defines_exactly_the_colour_tokens():
    names = re.findall(r"(--color-[\w-]+)\s*:", TOKENS_CSS)
    assert len(names) == len(set(names)), "a colour token is declared twice"
    assert set(names) == COLOUR_TOKENS


def test_colour_and_font_tokens_sit_on_root_in_the_tokens_layer():
    for kind, text, ancestors in walk(TOKENS_CSS):
        name = text.split(":", 1)[0]
        if kind == "declaration" and (name in COLOUR_TOKENS or name in FONT_TOKENS):
            assert ancestors == ("@layer gambol.tokens", ":root"), f"{name} in {ancestors}"


@pytest.mark.parametrize("token", sorted(COLOUR_TOKENS))
def test_every_colour_is_light_dark_hex(token):
    assert LIGHT_DARK.fullmatch(TOKENS[token]), f"{token}: {TOKENS[token]}"


@pytest.mark.parametrize(
    ("theme", "foreground", "background", "minimum"),
    [(theme, *pair) for theme in THEMES for pair in CONTRAST_PAIRS],
)
def test_contrast_pair(theme, foreground, background, minimum):
    colours = _colours(theme)
    ratio = contrast_ratio(colours[foreground], colours[background])
    assert ratio >= minimum, (
        f"{foreground} {colours[foreground]} on {background} {colours[background]}: "
        f"{ratio:.2f} < {minimum}"
    )


@pytest.mark.parametrize("theme", THEMES)
def test_category_colours_are_distinct(theme):
    colours = _colours(theme)
    categories = {n: oklab(colours[f"category-{n}"]) for n in range(1, 9)}
    for (a, lab_a), (b, lab_b) in itertools.combinations(categories.items(), 2):
        distance = math.dist(lab_a, lab_b)
        assert distance >= MIN_CATEGORY_DISTANCE, (
            f"category-{a} and category-{b} are too close: {distance:.3f}"
        )


# Fonts ---------------------------------------------------------------------


def test_defines_every_font_token():
    assert FONT_TOKENS <= set(TOKENS)


@pytest.mark.parametrize("role", ["heading", "body", "mono"])
def test_font_stacks_end_in_a_generic_family(role):
    assert re.search(r",\s*(sans-serif|serif|monospace)$", TOKENS[f"--font-{role}"])


def test_font_faces_swap_and_load_woff2():
    faces = FONT_FACE.findall(TOKENS_CSS)
    assert faces
    for face in faces:
        assert re.search(r"font-display\s*:\s*swap\s*;", face)
        assert re.search(r"""format\(\s*["']woff2["']\s*\)""", face)
        assert re.search(r"font-weight\s*:\s*\d+\s+\d+\s*;", face), "expected a variable weight range"


def test_font_urls_resolve_to_licensed_woff2_files():
    urls = _font_urls()
    assert urls
    for url in urls:
        assert url.startswith("fonts/"), url
        path = (ASSETS / url).resolve()
        assert path.is_file(), url
        with path.open("rb") as file:
            assert file.read(4) == b"wOF2", url
        licence = path.parent / "OFL.txt"
        assert licence.is_file(), licence
        assert "SIL OPEN FONT LICENSE Version 1.1" in licence.read_text()


def test_every_bundled_font_is_used():
    used = {(ASSETS / url).resolve() for url in _font_urls()}
    bundled = {path.resolve() for path in FONTS.rglob("*.woff2")}
    assert bundled == used
