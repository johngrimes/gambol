# Type

Gambol sets everything in Recursive, one variable family in three voices: casual, brush-like headings, a linear sans for body text, and its monospace for code. Playful but coherent. The font is self-hosted: `assets/tokens.css` declares its `@font-face` rule and loads the variable woff2 file (Latin subset) from `assets/fonts/recursive/`, beside its `OFL.txt`. Recursive is licensed under the SIL Open Font License 1.1 (Recursive Project Authors); Gambol's own CSS is MIT. [foundations.md](foundations.md) gives the sizes and weights for each use.

## Tokens

| Token | Value | Used for |
|---|---|---|
| `--font-heading` | Recursive | h1–h4, dialog titles, brand text |
| `--font-body` | Recursive | everything else |
| `--font-mono` | Recursive | code, kbd, identifiers |
| `--font-weight-regular` | 400 | body text |
| `--font-weight-medium` | 520 | labels, buttons, tabs, navigation items |
| `--font-weight-semibold` | 620 | h4, strong labels, counts |
| `--font-weight-heading` | 700 | h1–h3 |
| `--letter-spacing-heading` | `-0.005em` | tracking for h1–h2 |
| `--letter-spacing-caps` | `0.06em` | tracking for uppercase section labels |
| `--font-variation-heading` | `"MONO" 0, "CASL" 1` | casual voice for headings |
| `--font-variation-body` | `"MONO" 0, "CASL" 0` | linear voice for body text |
| `--font-variation-mono` | `"MONO" 1, "CASL" 0` | monospace voice for code |

The one file has axes MONO 0–1, CASL 0–1, weight 300–1000, slant 0 to −15 and CRSV. Italic uses the slant axis, declared as `font-style: oblique 0deg 15deg`. Recursive is wide and dark, so medium and semibold sit lower than usual. The file is 298 KB, downloaded once for all three voices.

Each font stack ends in system fallbacks, so text stays readable while the font loads (`font-display: swap`) or if it fails. Always set the variation token alongside the font token: `font-variation-settings` inherits as a whole, so code inside body text needs `--font-variation-mono` to reset the body's settings.

## Using the tokens

Use the tokens, never a font name, in the project's own CSS:

```css
.project-title {
  font-family: var(--font-heading);
  font-weight: var(--font-weight-heading);
  font-variation-settings: var(--font-variation-heading);
  letter-spacing: var(--letter-spacing-heading);
}
```

To avoid a visible swap on first load, preload the font:

```html
<link rel="preload" href="design-system/fonts/recursive/recursive-latin-full-normal.woff2" as="font" type="font/woff2" crossorigin>
```

The font comes from the Fontsource build of the Google Fonts release, unmodified. Keep `OFL.txt` with it when redistributing.
