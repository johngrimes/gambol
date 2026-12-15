"""Checks for the typeface option files and the fonts they load."""

import re

import pytest

from gambol_css import ASSETS, declarations, strip_comments

TYPEFACES = ["figtree", "fraunces", "recursive", "atkinson", "bricolage", "nunito"]

TOKENS = {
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

FONT_FACE = re.compile(r"@font-face\s*\{([^{}]*)\}")
TOKEN_LAYER = re.compile(r"\s*@layer\s+gambol\.tokens\s*\{\s*:root\s*\{([^{}]*)\}\s*\}\s*")
URL = re.compile(r"""url\(\s*["']?([^"')]+)["']?\s*\)""")
FONTS = ASSETS / "fonts"


def css(typeface: str) -> str:
    return strip_comments((ASSETS / "typefaces" / f"{typeface}.css").read_text())


def font_urls(typeface: str) -> list[str]:
    return URL.findall(css(typeface))


@pytest.mark.parametrize("typeface", TYPEFACES)
def test_defines_exactly_the_token_set(typeface):
    assert set(declarations(css(typeface))) == TOKENS


@pytest.mark.parametrize("typeface", TYPEFACES)
def test_declares_only_font_faces_and_the_token_layer(typeface):
    rest = FONT_FACE.sub("", css(typeface))
    layer = TOKEN_LAYER.fullmatch(rest)
    assert layer, "expected only @font-face rules and @layer gambol.tokens { :root { … } }"
    names = [
        statement.split(":", 1)[0].strip()
        for statement in layer.group(1).split(";")
        if statement.strip()
    ]
    assert sorted(names) == sorted(TOKENS)


@pytest.mark.parametrize("typeface", TYPEFACES)
def test_font_faces_swap_and_load_woff2(typeface):
    faces = FONT_FACE.findall(css(typeface))
    assert faces
    for face in faces:
        assert re.search(r"font-display\s*:\s*swap\s*;", face)
        assert re.search(r"""format\(\s*["']woff2["']\s*\)""", face)
        assert re.search(r"font-weight\s*:\s*\d+\s+\d+\s*;", face), "expected a variable weight range"


@pytest.mark.parametrize("typeface", TYPEFACES)
def test_urls_resolve_to_woff2_files(typeface):
    urls = font_urls(typeface)
    assert urls
    for url in urls:
        assert url.startswith("../fonts/"), url
        path = (ASSETS / "typefaces" / url).resolve()
        assert path.is_file(), url
        with path.open("rb") as file:
            assert file.read(4) == b"wOF2", url


@pytest.mark.parametrize("typeface", TYPEFACES)
def test_font_families_carry_their_licence(typeface):
    for url in font_urls(typeface):
        licence = (ASSETS / "typefaces" / url).resolve().parent / "OFL.txt"
        assert licence.is_file(), licence
        assert "SIL OPEN FONT LICENSE Version 1.1" in licence.read_text()


def test_every_bundled_font_is_used():
    used = {
        (ASSETS / "typefaces" / url).resolve()
        for typeface in TYPEFACES
        for url in font_urls(typeface)
    }
    bundled = {path.resolve() for path in FONTS.rglob("*.woff2")}
    assert bundled == used
