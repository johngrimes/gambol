# Colour

Gambol's colours are cream neutrals with a warm indigo-blue accent, like a painted boat against a sandstone wall: blue for action, but never cold. Every colour token lives in `assets/tokens.css` as `light-dark(light, dark)`, and every pair under [Contrast](#contrast) meets WCAG 2.2 AA in both themes; `tests/test_tokens.py` checks them. [foundations.md](foundations.md) says which token does which job.

The neutrals are warm in both themes, and the dark theme is a warm brown-black rather than blue-grey. Status colours stay recognisably green, amber, red and blue, with info leaning towards cyan so it stays distinct from the accent. Eight categorical colours serve user-chosen labels.

| Role | Token | Light | Dark |
|---|---|---|---|
| Canvas | `--color-canvas` | `#f9f5ec` | `#17130f` |
| Surface | `--color-surface` | `#fffefb` | `#1f1b16` |
| Text | `--color-text` | `#241d0f` | `#efe8e0` |
| Muted text | `--color-text-muted` | `#6c6352` | `#a39789` |
| Accent | `--color-accent` | `#3c54a3` | `#90a7f1` |
| Soft accent | `--color-accent-subtle` | `#dce6ff` | `#282f45` |
| Highlight | `--color-highlight` | `#fac547` | `#f2c35e` |
| Flag | `--color-flag` | `#b26500` | `#eb9e41` |

## Theme

Light or dark follows the operating system through `color-scheme`; set `data-theme="light"` or `data-theme="dark"` on `<html>` to force one. Nothing else is needed: `light-dark()` picks the right half of every token.

## Overriding a token

To adjust a colour for one app, redeclare the token on `:root` in the app's own stylesheet. Unlayered declarations beat every `gambol` layer whatever the load order, so no `!important` or extra specificity is needed. Always give both halves:

```css
:root {
  --color-accent: light-dark(#2f6b5a, #7cc2ad);
  --color-accent-hover: light-dark(#255c4c, #8ccfbb);
  --color-accent-active: light-dark(#1b4e3f, #9cdcc8);
}
```

An override must keep every pair under [Contrast](#contrast) that involves the token, in both themes. Change related tokens together: a new accent usually needs new `accent-hover`, `accent-active`, `accent-text`, `accent-subtle` and `focus` values, and possibly `text-on-accent`. To check, run the pair list from `tests/test_tokens.py` against the new values.

## Contrast

Each pair is foreground on background, with its minimum ratio. Every pair holds in light and in dark.

| Minimum | Foreground | Backgrounds |
|---|---|---|
| 4.5 | `text` | canvas, surface, surface-subtle, surface-hover, surface-active, surface-selected, surface-selected-strong, overlay, accent-subtle |
| 4.5 | `text-muted` | canvas, surface, surface-subtle, surface-hover, surface-selected, overlay |
| 4.5 | `accent-text` | canvas, surface, surface-subtle, overlay, accent-subtle |
| 4.5 | `text-on-accent` | accent, accent-hover, accent-active |
| 4.5 | `text-on-danger` | danger, danger-hover |
| 4.5 | `text-on-warning` | warning |
| 4.5 | `text-on-success` | success |
| 4.5 | `success-text`, `warning-text`, `danger-text`, `info-text` | its own `-subtle`, surface, overlay |
| 4.5 | `highlight-text` | highlight |
| 4.5 | `inverse-text` | inverse-surface |
| 3 | `border-control`, `border-control-hover` | canvas, surface, surface-subtle, overlay |
| 3 | `focus` | canvas, surface, surface-subtle, overlay, surface-selected |
| 3 | `accent` | canvas, surface, overlay |
| 3 | `danger` | surface |
| 3 | `flag` | canvas, surface, surface-selected |
| 3 | `category-1` to `category-8` | canvas, surface, surface-subtle |

`border` is decorative and `text-disabled` is exempt, so neither has a minimum. Status `-border` tokens outline a soft status fill whose text already carries the meaning, so they have no minimum either. The eight category colours of each theme are also kept at least 0.07 apart in OKLab, so neighbouring labels stay distinguishable.

## How the colours were made

The palette was generated from a few OKLCH choices (neutral hue and tint, accent hue and chroma, status and category hues), with the lightness of every text, border, focus, flag and category colour solved to clear its minimum by about 6% on all of its backgrounds. Treat `tokens.css` as the source of truth: edit hex values directly and let the tests confirm the result.
