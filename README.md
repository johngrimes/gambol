# Gambol

Gambol is a design system for my personal web applications, on desktop and
phone. It is plain CSS: tokens (custom properties) and components (`gambol-`
classes over semantic HTML). It ships no JavaScript and assumes no framework.
The look is a warm, friendly tool UI: efficient enough for a file browser or
an outliner, with soft corners and warm neutrals, in a light and a dark
theme, tested against WCAG 2.2 AA contrast and touch target sizes.

Gambol is packaged as an agent skill, so a coding agent that has it installed
builds and reviews UIs to the same rules.

## The look

Colour is the Harbour palette: cream neutrals with a warm indigo-blue
accent, and a warm brown-black dark theme. Type is
[Recursive](https://www.recursive.design), one variable family in three
voices: casual headings, a linear sans for body text and a monospace for
code.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/preview-dark.png" />
  <img
    src="docs/preview-light.png"
    alt="The Gambol component preview: a header with theme and density selects, a section list down the left, and cards showing headings, body text, lists, code, tags, a search field and buttons."
  />
</picture>

Open [preview.html](skills/gambol/assets/preview.html) in a browser to see
every component in every state. It switches light or dark and compact or
touch density.

## What is in the repository

| Path                                  | Holds                                                       |
| ------------------------------------- | ----------------------------------------------------------- |
| `skills/gambol/SKILL.md`              | How to adopt Gambol, build with it and check the result     |
| `skills/gambol/assets/tokens.css`     | Every colour, font, size, space, shape, motion and density value |
| `skills/gambol/assets/fonts/`         | The Recursive font file and its licence                     |
| `skills/gambol/assets/components.css` | Reset, bare element styles and every component              |
| `skills/gambol/references/`           | Foundations, colour, type, components, layouts, content     |
| `tests/`                              | Checks on contrast, token sets, fonts and classes           |

## Use it with a coding agent

```bash
bunx skills add johngrimes/gambol
```

The agent then reads [SKILL.md](skills/gambol/SKILL.md) whenever it builds or
changes the UI of one of these projects.

## Use it without an agent

1. Copy `tokens.css`, `components.css` and the `fonts/` folder from
   `skills/gambol/assets/` into a directory the project serves as static
   files, keeping `fonts/` beside `tokens.css`.
2. Load `tokens.css`, then `components.css`, before any project CSS.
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

Gambol is released under the [MIT licence](LICENSE). The bundled Recursive
font is the work of the Recursive Project Authors and is licensed under the
SIL Open Font License 1.1; its folder holds the licence. Icons in the
previews are from [Lucide](https://lucide.dev) (ISC licence).
