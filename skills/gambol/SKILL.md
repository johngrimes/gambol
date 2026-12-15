---
name: gambol
description: Gambol, John's design system for his personal web applications (jivedrive, prana-bindu and future projects) - plain CSS tokens and components giving a warm, friendly, accessible tool UI on desktop and phone, in any stack. Use when building, styling, restyling or reviewing the web UI of one of John's personal projects, when choosing its colours, type, spacing, icons or components, when making it work on a phone or by touch, or when the user mentions Gambol or gambol- classes.
---

# Gambol

Gambol is plain CSS: tokens (custom properties) and components (`gambol-`
classes over semantic HTML). It ships no JavaScript and assumes no framework.
A project copies the stylesheets and writes its own markup or component
wrappers.

The look is not final yet. Colour comes from one of six palettes and fonts
from one of six typefaces; `assets/explorer.html` shows the combinations on
screens from jivedrive and prana-bindu so the final pair can be chosen. Until
then a project loads one palette and one typeface alongside the decided
tokens.

| File                          | Holds                                                         |
| ----------------------------- | ------------------------------------------------------------- |
| `assets/tokens.css`           | Every decided value: type sizes, space, sizes, shape, motion, density |
| `assets/palettes/*.css`       | Six candidate palettes, each a full colour token set for light and dark |
| `assets/typefaces/*.css`      | Six candidate typefaces, each a full font token set with its `@font-face` rules |
| `assets/fonts/`               | The font files and their licences                             |
| `assets/components.css`       | Reset, bare element styles and every component                |
| `assets/preview.html`         | Every component in every state - open it to see the look      |
| `assets/explorer.html`        | Realistic app screens with a palette and typeface switcher    |
| `assets/switcher.js`          | The switcher used by the two pages above; never used by apps  |

## Adopt Gambol in a project

1. Copy `tokens.css`, `components.css`, the chosen `palettes/<id>.css`, the
   chosen `typefaces/<id>.css` and the `fonts/` folders that typeface uses
   into a `design-system/` directory the project serves as static files,
   keeping the `palettes/`, `typefaces/` and `fonts/` subfolders: typefaces
   load fonts from `../fonts/`.
2. Load, in this order and before any project CSS: `tokens.css`, the
   palette, the typeface, `components.css`.
3. Put `lang` on `<html>` and include
   `<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">`.
   `viewport-fit=cover` lets the page reach the screen edges on a phone;
   gambol keeps its bars clear of the notch and home indicator.

The copies stay byte-identical to the skill's files. A project changes
gambol only by redeclaring tokens on `:root` in its own stylesheet, for
example `:root { --color-accent: light-dark(#2f5d62, #6fb3b0); }`, keeping the
contrast that [foundations.md](references/foundations.md) documents for that
token in both themes.

## Build with Gambol

Work in this order for every screen.

1. **Pick a layout** from [references/layouts.md](references/layouts.md):
   top-bar app shell, three-pane workspace, list-detail, settings page, auth
   page or table page. The same markup serves desktop and phone.
2. **Compose it from components.** Find each in
   [references/components.md](references/components.md) and copy its markup,
   keeping element types and ARIA attributes. In a component framework, wrap
   the markup in the project's own components and keep the `gambol-`
   classes.
3. **Set state with attributes.** Gambol styles `:disabled`, `:checked`,
   `:indeterminate`, `aria-invalid`, `aria-current`, `aria-selected`,
   `aria-expanded`, `aria-pressed`, `aria-checked`, `aria-busy`,
   `aria-sort`, `hidden`, `open` and a few documented `data-` attributes.
   Setting the attribute is what changes the look, so the accessible state
   and the visual state always agree.
4. **Supply behaviour.** Native elements carry it where they can
   (`<dialog>`, `<details>`, `<select>`, `<progress>`). Menus, comboboxes,
   trees, tabs, toasts, drag and drop and swipe need script: use the
   project's headless library if it has one, otherwise follow the behaviour
   contract in the component reference.
5. **Write the words** to [references/content.md](references/content.md):
   Australian English, sentence case, verb-first buttons, feedback for every
   action.
6. **Write project CSS only for what Gambol lacks**, usually layout peculiar
   to one screen. Take every colour, space, size, radius and font from a
   token, following [references/foundations.md](references/foundations.md).
   Prefix project classes with the project's name, never `gambol-`. If a
   component is missing, compose it from existing ones and tell the user, so
   it can be added to Gambol.

## Choosing the look

Open `assets/explorer.html` in a browser. The bar at the top switches
palette, typeface, light or dark, and compact or touch density; the palette
and typeface cards below it show every option at once and pick one on click.
The screen gallery shows each recreated jivedrive and prana-bindu screen
(`assets/screens/`) at desktop and phone size, and its compare view lays one
screen out in all six palettes, all six typefaces, or light and dark side by
side. The address keeps the combination so it can be bookmarked or shared,
and the link to `preview.html` carries it across. [references/palettes.md](references/palettes.md)
and [references/typefaces.md](references/typefaces.md) describe each option.
Once a pair is chosen, its values are folded into `tokens.css` and the other
options are removed, in a separate change.

## Check before finishing

A screen is finished when all of these hold.

- **Tokens only.** This prints nothing when run over the project's own
  stylesheets (here `src`), excluding `design-system/`:

  ```bash
  rg -n '#[0-9a-fA-F]{3,8}\b|\b(rgb|hsl|oklch|oklab)a?\(|\b[0-9.]+(px|rem|em)\b' src --glob '*.css'
  ```

  The only allowed literal is the `48rem` in the breakpoint media query.
  Positions that script measures at run time (a floating menu, a swipe
  offset) are not literals.
- **Keyboard.** Every interactive element is reachable with Tab, operable
  with the keys its role implies, and shows the focus ring.
- **Touch.** With `data-density="touch"` and the window 390px wide, every
  control is at least 44px high (36px for a small variant) and every action
  is reachable without hover.
- **axe.** axe-core reports no WCAG 2.2 AA violations in light and in dark,
  with each dialog, menu and listbox open in turn. Wait half a second after
  switching theme before checking, because colours transition.
- **Reflow.** At 320px wide the page does not scroll sideways. Only tables
  inside `gambol-table-wrap`, tab lists and day strips scroll sideways.
- **Both themes viewed.** Screenshot each and compare with
  `assets/preview.html`, or `assets/explorer.html` at phone width.

## Change Gambol itself

Gambol lives in `github.com/johngrimes/gambol`. To add or change a token or
component: edit the files under `skills/gambol/assets/`, show the change in
`preview.html` (and in `explorer.html` if it affects an app screen), document
it in the references, raise the version in the header comment of the
stylesheets you changed, and run `uv run --with pytest pytest tests`. The
tests check contrast for every documented colour pairing in every palette,
that every palette and typeface defines the same tokens, the touch density,
that hover styles apply only where the pointer hovers, and that the preview
and references cover every class.
