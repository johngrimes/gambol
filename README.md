# Gambol

Gambol is a design system for my personal web applications, on desktop and
phone. It is plain CSS: tokens (custom properties) and components (`gambol-`
classes over semantic HTML). It ships no JavaScript and assumes no framework.
The look is a warm, friendly tool UI: efficient enough for a file browser or
an outliner, with soft corners and warm neutrals, in a light and a dark
theme, tested against WCAG 2.2 AA contrast and touch target sizes.

Gambol is packaged as an agent skill, so a coding agent that has it installed
builds and reviews UIs to the same rules.

## Choosing the look

The palette and typeface are not chosen yet. There are six of each:

| Palettes    | Typefaces (heading / body / code)                                  |
| ----------- | ------------------------------------------------------------------ |
| Teal paper  | Figtree / Figtree / JetBrains Mono                                 |
| Terracotta  | Fraunces / Source Sans 3 / Source Code Pro                         |
| Moss        | Recursive (casual / linear / mono)                                 |
| Plum        | Atkinson Hyperlegible Next / same / Atkinson Hyperlegible Mono     |
| Harbour     | Bricolage Grotesque / Instrument Sans / Geist Mono                 |
| Coral       | Nunito / Nunito Sans / Fira Code                                   |

Open [explorer.html](skills/gambol/assets/explorer.html) in a browser to
compare them. It switches palette, typeface, light or dark and compact or
touch density over screens recreated from JiveDrive and prana-bindu, and can
lay one screen out in every palette or every typeface side by side.
[preview.html](skills/gambol/assets/preview.html) shows every component in
every state with the same switcher.

## What is in the repository

| Path                                  | Holds                                                       |
| ------------------------------------- | ----------------------------------------------------------- |
| `skills/gambol/SKILL.md`              | How to adopt Gambol, build with it and check the result     |
| `skills/gambol/assets/tokens.css`     | Every decided size, space, shape, motion and density value  |
| `skills/gambol/assets/palettes/`      | The six candidate palettes                                  |
| `skills/gambol/assets/typefaces/`     | The six candidate typefaces                                 |
| `skills/gambol/assets/fonts/`         | Font files and their licences                               |
| `skills/gambol/assets/components.css` | Reset, bare element styles and every component              |
| `skills/gambol/assets/screens/`       | JiveDrive and prana-bindu screens built with Gambol         |
| `skills/gambol/references/`           | Foundations, components, layouts, content, palettes, typefaces |
| `tests/`                              | Checks on contrast, token sets, fonts, classes and screens  |

## Use it with a coding agent

```bash
bunx skills add johngrimes/gambol
```

The agent then reads [SKILL.md](skills/gambol/SKILL.md) whenever it builds or
changes the UI of one of these projects.

## Use it without an agent

1. Copy `tokens.css`, `components.css`, one palette, one typeface and the
   font folders that typeface uses from `skills/gambol/assets/` into a
   directory the project serves as static files, keeping the `palettes/`,
   `typefaces/` and `fonts/` subfolders.
2. Load `tokens.css`, the palette, the typeface, then `components.css`,
   before any project CSS.
3. Write semantic HTML with `gambol-` classes, taking the markup for each
   component from [components.md](skills/gambol/references/components.md).

```html
<!doctype html>
<html lang="en-AU">
  <head>
    <meta charset="utf-8" />
    <meta
      name="viewport"
      content="width=device-width, initial-scale=1, viewport-fit=cover"
    />
    <link rel="stylesheet" href="design-system/tokens.css" />
    <link rel="stylesheet" href="design-system/palettes/teal-paper.css" />
    <link rel="stylesheet" href="design-system/typefaces/figtree.css" />
    <link rel="stylesheet" href="design-system/components.css" />
  </head>
  <body>
    <button class="gambol-btn gambol-btn-primary" type="button">
      Save changes
    </button>
  </body>
</html>
```

## Run the checks

```bash
uv run --with pytest pytest tests
```

## Licence

Gambol is released under the [MIT licence](LICENSE). The bundled fonts are
the work of their authors and are licensed under the SIL Open Font License
1.1; each font folder holds its licence. Icons in the previews are from
[Lucide](https://lucide.dev) (ISC licence).
