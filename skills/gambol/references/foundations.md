# Gambol foundations

This page says which token does which job. Values live in three places:
`assets/tokens.css` (everything decided), the chosen `assets/palettes/*.css`
(colour) and the chosen `assets/typefaces/*.css` (fonts). Name a token, never
a value: the palette and typeface are still being chosen, and the touch
density changes sizes at run time.

## Colour

Every colour token has a light and a dark value, written with
`light-dark()`. Choose the token by the job it does, not by the colour it
happens to be in one palette.

| Job                                                         | Token                                              |
| ----------------------------------------------------------- | -------------------------------------------------- |
| Page background, rail, sidebars                             | `--color-canvas`                                   |
| Main column, cards, panels, inputs                          | `--color-surface`                                  |
| Table headers, code blocks, neutral badges, disabled fills  | `--color-surface-subtle`                           |
| Something under the pointer                                 | `--color-surface-hover`                            |
| Something pressed; progress tracks; skeletons               | `--color-surface-active`                           |
| A selected row                                              | `--color-surface-selected`                         |
| The current navigation item; a selected row with focus      | `--color-surface-selected-strong`                  |
| Menus, popovers, dialogs, sheets                            | `--color-overlay` with `--shadow-overlay`          |
| Toasts and tooltips                                         | `--color-inverse-surface`, `--color-inverse-text`  |
| Lines between regions and rows                              | `--color-border`                                   |
| The edge of a control the user must find                    | `--color-border-control` (`-hover` under pointer)  |
| Body text and headings                                      | `--color-text`                                     |
| Hints, meta lines, placeholders                             | `--color-text-muted`                               |
| Text of a disabled control                                  | `--color-text-disabled`                            |
| Primary button, checked marks, selected tab or day          | `--color-accent` with `--color-text-on-accent`     |
| Links and accent text on a surface                          | `--color-accent-text`                              |
| Tag pills, soft buttons, drop-target tint                   | `--color-accent-subtle`                            |
| Focus ring                                                  | `--color-focus`                                    |
| Search matches (`<mark>`)                                   | `--color-highlight`, `--color-highlight-text`      |
| Flags, stars, favourites                                    | `--color-flag`                                     |
| Colours a user picks for their own labels                   | `--color-category-1` to `--color-category-8`       |

Rules:

- The accent marks the single most likely action and the current
  selection. One primary button per screen or dialog.
- `--color-border` is decoration and has no contrast guarantee. Anything the
  user has to see to operate uses `--color-border-control`.
- Shadows belong to things that float: `--shadow-overlay` on overlays,
  `--shadow-raised` on a raised card or the FAB. Everything else is separated
  by a border or a change of surface.
- Muted text is safe on canvas, surface, subtle, hover, selected and overlay
  backgrounds. Anywhere else, use `--color-text`.

### Status

Four statuses each have a trio: `-text`, `-subtle` (a tint to sit behind
it) and `-border` (the edge of the tint). Badges and alerts use the trio
together; a message on a plain surface uses `-text` alone. Solid fills
(`--color-danger`, `--color-warning`, `--color-success`, each with its
`--color-text-on-*`) are for count badges that must shout, and
`--color-danger` is the fill of a destructive button.

| Status    | Means                                       | Examples                         |
| --------- | ------------------------------------------- | -------------------------------- |
| `success` | Done as intended                            | Uploaded, claimed, reviewed      |
| `warning` | Needs a look soon, or done with a caveat    | Due soon, link expires, pending  |
| `danger`  | Failed, invalid, overdue or destructive     | Overdue, upload failed, delete   |
| `info`    | In progress, or worth knowing               | Running, waiting for passkey     |
| (none)    | No judgement                                | Idle, expired, counts            |

Colour never carries meaning alone: pair it with a word, an icon or a shape
(the status mark's dashed and dotted borders exist for this reason).

### Contrast

Each palette is tested (`tests/test_palettes.py`) to WCAG 2.2 AA in both
themes: 4.5:1 for text against every background it is documented for, and
3:1 for control edges, focus rings, accent fills, flags and category
colours. A project that overrides a colour keeps the same ratios.

## Type

Three families come from the typeface: `--font-heading` for `h1` to `h4`
and dialog titles, `--font-body` for everything else, `--font-mono` for code,
keyboard keys and identifiers. Some typefaces use variable axes; headings,
body and code apply `--font-variation-heading`, `--font-variation-body` and
`--font-variation-mono`, so project CSS that sets a font family sets the
matching variation too.

| Use                                         | Size token | Compact  | Touch    | Weight token              |
| ------------------------------------------- | ---------- | -------- | -------- | ------------------------- |
| Hero title on sign-in and consent pages     | `3xl`      | 36 on 44 | 36 on 44 | `--font-weight-heading`   |
| Page title (`h1`), one per page             | `2xl`      | 26 on 34 | 26 on 34 | `--font-weight-heading`   |
| Section heading (`h2`)                      | `xl`       | 20 on 28 | 20 on 28 | `--font-weight-heading`   |
| Dialog, empty-state, subsection title (`h3`)| `lg`       | 16 on 24 | 18 on 24 | `--font-weight-heading`   |
| Panel title (`h4`)                          | `md`       | 14 on 20 | 16 on 24 | `--font-weight-semibold`  |
| Body, controls, rows                        | `md`       | 14 on 20 | 16 on 24 | `--font-weight-regular`   |
| Labels, buttons, tabs, nav items            | `md`       | 14 on 20 | 16 on 24 | `--font-weight-medium`    |
| Hints, meta lines, badges, section labels   | `sm`       | 12 on 16 | 13 on 18 | regular or medium         |
| Counts in badges and calendar cells         | `xs`       | 11 on 14 | 12 on 16 | `--font-weight-semibold`  |
| Code                                        | `code`     | 13 on 20 | 15 on 22 | `--font-weight-regular`   |

Pair each `--font-size-*` with the `--line-height-*` of the same name.
Uppercase section labels use `sm`, medium weight and
`--letter-spacing-caps`. Numbers that line up (sizes, counts, dates in
columns) use `font-variant-numeric: tabular-nums`. Emphasis in running text
is italic, not bold.

## Space

A 4px unit; the token number is the multiple of 4px.

| Relationship                                                  | Token        |
| ------------------------------------------------------------- | ------------ |
| Hairline nudges: a badge inside a button, a dot beside text   | `--space-05` |
| Label to its control, hint or error; icon to tight text       | `--space-1`  |
| Icon to label; controls side by side; items in a meta line    | `--space-2`  |
| Padding inside controls and rows                              | `--space-3`  |
| Fields in a form; padding in panels and cards                 | `--space-4`  |
| Between a page header and its content                         | `--space-5`  |
| Page padding; between sections                                | `--space-6`  |
| Between major page regions on wide screens                    | `--space-8`  |
| Empty states and other deliberate emptiness                   | `--space-12` |
| Hero spacing on sign-in pages                                 | `--space-16` |

Siblings are spaced by their container's `gap` (`gambol-stack`,
`gambol-row`, `gambol-cluster`), not by margins on the children.

## Size and density

Two densities, chosen by the pointing device:

| Token               | Compact | Touch | Sizes                                       |
| ------------------- | ------- | ----- | ------------------------------------------- |
| `--size-control`    | 36px    | 44px  | Buttons, inputs, selects                    |
| `--size-control-sm` | 28px    | 36px  | Controls inside rows, toolbars and chips    |
| `--size-row`        | 40px    | 48px  | List, outline, tree and sidebar rows        |
| `--size-icon`       | 18px    | 20px  | Icons                                       |
| `--size-icon-sm`    | 14px    | 16px  | Icons in meta lines and chips               |
| `--size-mark`       | 18px    | 22px  | Status marks, checkboxes, radios            |

- Compact applies with a mouse or trackpad; touch applies under
  `(pointer: coarse)`. `data-density="compact"` or `data-density="touch"` on
  `<html>` forces one, for checking touch on a desktop or keeping a kiosk in
  touch.
- Touch raises body text to 16px, because iOS zooms the page into any
  focused input whose text is smaller.
- Project CSS that sizes itself from these tokens follows the density with no
  extra rules.
- Nothing interactive is smaller than `--size-control-sm` in either
  dimension. A visual mark smaller than that (a status circle, a checkbox)
  sits inside a larger hit area.

## Screen width

One breakpoint: `@media (max-width: 48rem)`. Below it, each layout takes its
phone form (see [layouts.md](layouts.md)): sidebars become drawers, the
inspector becomes a full-screen sheet, the rail becomes a bottom tab bar,
dialogs and menus become bottom sheets. Width and density are independent: a
tablet is wide with touch; a narrow desktop window is narrow and compact.
Project CSS uses the same breakpoint and no other.

## Pointer and touch

- Hover styles go inside `@media (hover: hover)`, because a touch screen
  leaves a hover on the last thing tapped.
- Every control has an `:active` (pressed) style; it is the only feedback a
  tap gets, since gambol turns off the browser's tap highlight.
- Nothing is reachable by hover alone. Row actions that appear on hover with
  a mouse are always visible under `(hover: none)`.
- Double-tap zoom is suppressed with `touch-action: manipulation`; pinch zoom
  stays, so the viewport meta never sets `user-scalable=no` or
  `maximum-scale`.

## Safe areas

`--safe-top`, `--safe-right`, `--safe-bottom` and `--safe-left` are the
screen edges taken by a notch, rounded corners or the home indicator. The top
bar, bottom tab bar, FAB, sheets and toast region already allow for them.
Anything a project fixes to a screen edge adds them itself, e.g.
`inset-block-end: calc(var(--space-4) + var(--safe-bottom))`. They are zero
unless the viewport meta includes `viewport-fit=cover`.

## Shape

| Token                | Value | On                                                   |
| -------------------- | ----- | ---------------------------------------------------- |
| `--radius-sm`        | 4px   | Date chips, kbd, chips inside inputs                 |
| `--radius-control`   | 8px   | Buttons, inputs, menu items, badges, rows            |
| `--radius-container` | 12px  | Cards, panels, menus, popovers, alerts, tables       |
| `--radius-sheet`     | 16px  | Dialogs and the top corners of bottom sheets         |
| `--radius-full`      | pill  | Tag pills, avatars, the FAB, status circles, toggles |

## Motion

Transitions use `--duration-fast` and `--easing` for colour and state
changes; sheets and drawers slide in over `--duration-medium`. Nothing
animates on page load or scroll. The spinner, the indeterminate progress bar,
the skeleton and the saving pulse are the only continuous motion, and under
`prefers-reduced-motion` transitions become instant and the spinner slows.

## Icons

[Lucide](https://lucide.dev) (ISC licence), inline SVG, coloured by
`currentColor`, at `--size-icon` (or `--size-icon-sm` in meta lines) with
stroke width `--icon-stroke`. An icon beside a visible label is
`aria-hidden="true"`; an icon-only button carries `aria-label`. Copy an icon
from `https://unpkg.com/lucide-static/icons/<name>.svg`, keeping its
`viewBox`.

## Themes

The theme follows the operating system; `data-theme="light"` or
`data-theme="dark"` on `<html>` forces one. A screen built from tokens works
in both with no extra CSS. Images, illustrations and user-chosen colours need
checking in both.

## Browser support

Gambol keeps to CSS that is Baseline widely available: nesting, `:has()`,
`light-dark()`, `color-mix()`, cascade layers, `<dialog>`, `env()`. It does
not rely on the `popover` attribute or anchor positioning, which is why menus
and tooltips are positioned inside a `gambol-anchor` wrapper. Project CSS
keeps to the same floor.
