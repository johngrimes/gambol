"""Checks for the palette files: token set, value form, contrast and categories."""

import itertools
import math
import re

import pytest

from gambol_css import ASSETS, contrast_ratio, declarations, oklab, strip_comments

PALETTES = ["teal-paper", "terracotta", "moss", "plum", "harbour", "coral"]
THEMES = ["light", "dark"]

EXPECTED_TOKENS = {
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


def _pairs(foregrounds, backgrounds, minimum):
    return [(f, b, minimum) for f in foregrounds for b in backgrounds]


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


def _source(palette: str) -> str:
    return (ASSETS / "palettes" / f"{palette}.css").read_text(encoding="utf-8")


def _colours(palette: str, theme: str) -> dict[str, str]:
    """Return token name (without --color-) to hex for one theme."""
    index = THEMES.index(theme) + 1
    return {
        name.removeprefix("--color-"): LIGHT_DARK.fullmatch(value).group(index)
        for name, value in declarations(_source(palette)).items()
    }


def test_contrast_function_matches_known_values():
    assert contrast_ratio("#000000", "#ffffff") == pytest.approx(21.0)
    assert contrast_ratio("#ffffff", "#000000") == pytest.approx(21.0)
    assert contrast_ratio("#767676", "#ffffff") == pytest.approx(4.54, abs=0.01)
    assert contrast_ratio("#777777", "#ffffff") < 4.5
    assert contrast_ratio("#abcdef", "#abcdef") == pytest.approx(1.0)


def test_exactly_the_documented_palettes_exist():
    found = {path.stem for path in (ASSETS / "palettes").glob("*.css")}
    assert found == set(PALETTES)


@pytest.mark.parametrize("palette", PALETTES)
def test_header_names_version_and_licence(palette):
    header = re.match(r"\s*/\*.*?\*/", _source(palette), re.DOTALL)
    assert header, "palette must open with a header comment"
    assert "version 0.1.0" in header.group(0)
    assert "MIT" in header.group(0)


@pytest.mark.parametrize("palette", PALETTES)
def test_declarations_sit_inside_the_tokens_layer(palette):
    css = " ".join(strip_comments(_source(palette)).split())
    assert re.fullmatch(r"@layer gambol\.tokens \{ :root \{ [^{}]* \} \}", css)


@pytest.mark.parametrize("palette", PALETTES)
def test_defines_exactly_the_contract_tokens(palette):
    css = strip_comments(_source(palette))
    names = re.findall(r"(--[\w-]+)\s*:", css)
    assert len(names) == len(set(names)), "a token is declared twice"
    assert set(names) == EXPECTED_TOKENS


@pytest.mark.parametrize("palette", PALETTES)
def test_every_value_is_light_dark_hex(palette):
    for name, value in declarations(_source(palette)).items():
        assert LIGHT_DARK.fullmatch(value), f"{name}: {value}"


@pytest.mark.parametrize(
    ("palette", "theme", "foreground", "background", "minimum"),
    [
        (palette, theme, *pair)
        for palette in PALETTES
        for theme in THEMES
        for pair in CONTRAST_PAIRS
    ],
)
def test_contrast_pair(palette, theme, foreground, background, minimum):
    colours = _colours(palette, theme)
    ratio = contrast_ratio(colours[foreground], colours[background])
    assert ratio >= minimum, (
        f"{foreground} {colours[foreground]} on {background} {colours[background]}: "
        f"{ratio:.2f} < {minimum}"
    )


@pytest.mark.parametrize("theme", THEMES)
@pytest.mark.parametrize("palette", PALETTES)
def test_category_colours_are_distinct(palette, theme):
    colours = _colours(palette, theme)
    categories = {n: oklab(colours[f"category-{n}"]) for n in range(1, 9)}
    for (a, lab_a), (b, lab_b) in itertools.combinations(categories.items(), 2):
        distance = math.dist(lab_a, lab_b)
        assert distance >= MIN_CATEGORY_DISTANCE, (
            f"category-{a} and category-{b} are too close: {distance:.3f}"
        )
