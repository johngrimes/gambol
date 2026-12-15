"""Shared helpers for the Gambol CSS checks."""

import re
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "skills" / "gambol" / "assets"

_COMMENT = re.compile(r"/\*.*?\*/", re.DOTALL)
_DECLARATION = re.compile(r"(--[\w-]+)\s*:\s*([^;]+);")


def strip_comments(css: str) -> str:
    """Return the CSS with every /* … */ comment removed."""
    return _COMMENT.sub("", css)


def declarations(css: str) -> dict[str, str]:
    """Return the custom property declarations in the CSS, by name."""
    return {
        name: " ".join(value.split())
        for name, value in _DECLARATION.findall(strip_comments(css))
    }


def _hex_channels(colour: str) -> tuple[float, float, float]:
    """Return the linear-light sRGB channels of a #rrggbb colour."""
    channels = []
    for i in (1, 3, 5):
        c = int(colour[i : i + 2], 16) / 255
        channels.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return channels[0], channels[1], channels[2]


def relative_luminance(colour: str) -> float:
    """Return the WCAG 2.2 relative luminance of a #rrggbb colour."""
    r, g, b = _hex_channels(colour)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(a: str, b: str) -> float:
    """Return the WCAG 2.2 contrast ratio between two #rrggbb colours."""
    lighter, darker = sorted((relative_luminance(a), relative_luminance(b)), reverse=True)
    return (lighter + 0.05) / (darker + 0.05)


def oklab(colour: str) -> tuple[float, float, float]:
    """Return the OKLab coordinates (L, a, b) of a #rrggbb colour."""
    r, g, b = _hex_channels(colour)
    l = 0.4122214708 * r + 0.5363377050 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l, m, s = (x ** (1 / 3) for x in (l, m, s))
    return (
        0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s,
        1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s,
        0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s,
    )


def walk(css: str):
    """Yield (kind, text, ancestors) for each prelude and declaration in the CSS.

    kind is "prelude" for the text before a "{" and "declaration" for the text
    before a ";" or a "}". ancestors is the tuple of enclosing preludes,
    outermost first. Comments must already be stripped; strings containing
    braces or semicolons are not supported.
    """
    stack: list[str] = []
    buffer = ""
    depth_paren = 0
    for char in css:
        if char == "(":
            depth_paren += 1
        elif char == ")":
            depth_paren -= 1
        if depth_paren == 0 and char == "{":
            prelude = " ".join(buffer.split())
            yield "prelude", prelude, tuple(stack)
            stack.append(prelude)
            buffer = ""
        elif depth_paren == 0 and char in ";}":
            text = " ".join(buffer.split())
            if text:
                yield "declaration", text, tuple(stack)
            buffer = ""
            if char == "}":
                stack.pop()
        else:
            buffer += char
