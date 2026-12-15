# Palettes

A palette is one file in `assets/palettes/` that defines every colour token, each as `light-dark(light, dark)`. All six palettes define exactly the same tokens, so any palette can replace any other without touching components or app code. Every palette meets WCAG 2.2 AA in both themes for the pairs listed under [Contrast](#contrast); `tests/test_palettes.py` checks them.

All six share the same character: warm neutrals (never cold blue-grey), warm-tinted dark themes, status colours that stay recognisably green, amber, red and blue, and eight categorical colours for user-chosen labels. They differ in neutral tint, accent and mood.

## Teal paper (`teal-paper.css`)

An evolution of prana-bindu's current palette: paper-white canvas, warm grey neutrals, a deep, calm teal for actions and a gold highlight. Selection is a soft sage-teal rather than the old cool blue. The quietest of the set.

| Role | Token | Light | Dark |
|---|---|---|---|
| Canvas | `--color-canvas` | `#f8f6f0` | `#13120e` |
| Surface | `--color-surface` | `#ffffff` | `#1b1915` |
| Text | `--color-text` | `#211e16` | `#ebeae2` |
| Accent | `--color-accent` | `#2b5e63` | `#6eb3b0` |
| Highlight | `--color-highlight` | `#f9b64f` | `#eeb65c` |

## Terracotta (`terracotta.css`)

Sun-warmed sand neutrals with a fired-clay accent. Earthy and hand-made in feel; the warmest of the set, with softer, earthier category colours.

| Role | Token | Light | Dark |
|---|---|---|---|
| Canvas | `--color-canvas` | `#faf2ea` | `#16100c` |
| Surface | `--color-surface` | `#fffcf9` | `#1e1814` |
| Text | `--color-text` | `#271c0f` | `#f2e7e0` |
| Accent | `--color-accent` | `#a4512e` | `#de8e69` |
| Highlight | `--color-highlight` | `#f4cd4b` | `#ebc75e` |

## Moss (`moss.css`)

Stone neutrals with a trace of lichen and an olive green accent. Grounded and botanical, with muted category colours; success is pushed towards blue-green so it stays distinct from the accent.

| Role | Token | Light | Dark |
|---|---|---|---|
| Canvas | `--color-canvas` | `#f5f5ed` | `#12120d` |
| Surface | `--color-surface` | `#fefefb` | `#1a1a15` |
| Text | `--color-text` | `#1f1f14` | `#eaeae1` |
| Accent | `--color-accent` | `#50672f` | `#9cb66f` |
| Highlight | `--color-highlight` | `#f4c947` | `#eec55e` |

## Plum (`plum.css`)

Warm greige neutrals with a deep aubergine accent. Rich and a little dramatic, with an evening mood; the dark theme leans faintly towards plum.

| Role | Token | Light | Dark |
|---|---|---|---|
| Canvas | `--color-canvas` | `#f9f3f0` | `#151013` |
| Surface | `--color-surface` | `#fffdfc` | `#1d171b` |
| Text | `--color-text` | `#241c17` | `#f1e6ec` |
| Accent | `--color-accent` | `#73396f` | `#cb95ce` |
| Highlight | `--color-highlight` | `#f8c153` | `#eec066` |

## Harbour (`harbour.css`)

Cream neutrals with a warm indigo-blue accent, like a painted boat against a sandstone wall. The most familiar of the set: blue for action, but never cold. Info is shifted towards cyan so it stays distinct from the accent.

| Role | Token | Light | Dark |
|---|---|---|---|
| Canvas | `--color-canvas` | `#f9f5ec` | `#17130f` |
| Surface | `--color-surface` | `#fffefb` | `#1f1b16` |
| Text | `--color-text` | `#241d0f` | `#efe8e0` |
| Accent | `--color-accent` | `#3c54a3` | `#90a7f1` |
| Highlight | `--color-highlight` | `#fac547` | `#f2c35e` |

## Coral (`coral.css`)

Blush-tinted neutrals with a lively coral-red accent and the most saturated category colours. Bright and cheerful; danger is pushed towards crimson so it stays distinct from the accent.

| Role | Token | Light | Dark |
|---|---|---|---|
| Canvas | `--color-canvas` | `#fcf3f1` | `#17100f` |
| Surface | `--color-surface` | `#fffefd` | `#1f1717` |
| Text | `--color-text` | `#281a18` | `#f3e6e5` |
| Accent | `--color-accent` | `#c44132` | `#eb8373` |
| Highlight | `--color-highlight` | `#f3d350` | `#eccb61` |

## Adopting a palette

Load exactly one palette, after `tokens.css` and before the typeface and `components.css`:

```html
<link rel="stylesheet" href="gambol/tokens.css">
<link rel="stylesheet" href="gambol/palettes/harbour.css">
<link rel="stylesheet" href="gambol/typefaces/figtree.css">
<link rel="stylesheet" href="gambol/components.css">
```

The palette's declarations sit in the `gambol.tokens` layer, which `tokens.css` declares first. Light or dark follows the operating system through `color-scheme`; set `data-theme="light"` or `data-theme="dark"` on `<html>` to force one. Nothing else is needed: `light-dark()` picks the right half of every token.

## Overriding a token

To adjust a colour for one app, redeclare the token on `:root` in the app's own stylesheet. Unlayered declarations beat every `gambol` layer whatever the load order, so no `!important` or extra specificity is needed. Always give both halves:

```css
:root {
  --color-accent: light-dark(#2f6b5a, #7cc2ad);
  --color-accent-hover: light-dark(#255c4c, #8ccfbb);
  --color-accent-active: light-dark(#1b4e3f, #9cdcc8);
}
```

An override must keep every pair under [Contrast](#contrast) that involves the token, in both themes. Change related tokens together: a new accent usually needs new `accent-hover`, `accent-active`, `accent-text`, `accent-subtle` and `focus` values, and possibly `text-on-accent`. A quick way to check is to copy the palette into the project, edit it there, and run the pair list from `tests/test_palettes.py` against it.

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

## How the palettes were made

Each palette was generated from a few OKLCH choices (neutral hue and tint, accent hue and chroma, status and category hues), with the lightness of every text, border, focus, flag and category colour solved to clear its minimum by about 6% on all of its backgrounds. Treat the files as the source of truth: edit hex values directly and let the tests confirm the result.
