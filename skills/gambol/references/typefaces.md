# Typefaces

Gambol offers six typeface options. Each is one file, `assets/typefaces/<id>.css`, that declares its `@font-face` rules and defines the same set of font tokens. The fonts are self-hosted variable woff2 files (Latin subset) in `assets/fonts/<family>/`, each folder with its `OFL.txt`. All the fonts are licensed under the SIL Open Font License 1.1; Gambol's own CSS is MIT.

## Tokens

Every typeface file defines exactly these tokens, inside `@layer gambol.tokens`:

| Token | Used for |
|---|---|
| `--font-heading` | h1–h4, dialog titles, brand text |
| `--font-body` | everything else |
| `--font-mono` | code, kbd, identifiers |
| `--font-weight-regular` | body text |
| `--font-weight-medium` | labels, buttons, tabs, navigation items |
| `--font-weight-semibold` | h4, strong labels, counts |
| `--font-weight-heading` | h1–h3 |
| `--letter-spacing-heading` | tracking for h1–h2 |
| `--letter-spacing-caps` | tracking for uppercase section labels |
| `--font-variation-heading` | `font-variation-settings` for headings |
| `--font-variation-body` | `font-variation-settings` for body text |
| `--font-variation-mono` | `font-variation-settings` for code |

Each font stack ends in system fallbacks, so text stays readable while fonts load (`font-display: swap`) or if they fail. Always set the variation token alongside the font token: `font-variation-settings` inherits as a whole, so code inside body text needs `--font-variation-mono` to reset the body's settings.

## The options

Sizes are the woff2 files a page can download. Italic files load only when italic text appears, so the first figure is what a page without italics downloads.

### Figtree (`figtree`)

A clean, friendly geometric sans for headings and body alike. The plainest option.

- Headings and body: Figtree (weight 300–900, with italic). Headings at 700, tracked `-0.015em`.
- Code: JetBrains Mono (weight 100–800).
- Licences: OFL 1.1 (Figtree Project Authors; JetBrains Mono Project Authors).
- Weight: 59 KB, 80 KB with italic.

### Fraunces (`fraunces`)

Warm, bookish headings in a soft old-style serif over a sober, compact humanist sans. The most characterful option.

- Headings: Fraunces (optical size 9–144, weight 100–900, SOFT, WONK), set fully soft (`"SOFT" 100`) with the wonky letters off (`"WONK" 0`); the optical size follows the font size. Headings at 600: the face carries its weight in contrast.
- Body: Source Sans 3 (weight 200–900, with italic). It runs light at 14px, so medium is 550 and semibold 650.
- Code: Source Code Pro (weight 200–900).
- Licences: OFL 1.1 (Fraunces Project Authors; Adobe, with Reserved Font Name "Source").
- Weight: 168 KB, 196 KB with italic.

### Recursive (`recursive`)

One variable family in three voices: casual, brush-like headings, a linear sans for body, and its monospace for code. Playful but coherent.

- One file (MONO 0–1, CASL 0–1, weight 300–1000, slant 0 to −15, CRSV) serves all three roles through the variation tokens: headings `"MONO" 0, "CASL" 1`, body `"MONO" 0, "CASL" 0`, code `"MONO" 1, "CASL" 0`. Italic uses the slant axis, declared as `font-style: oblique 0deg 15deg`.
- Recursive is wide and dark, so medium is 520 and semibold 620; headings at 700.
- Licence: OFL 1.1 (Recursive Project Authors).
- Weight: 298 KB, the heaviest option, but a single file.

### Atkinson Hyperlegible (`atkinson`)

Maximum legibility: letters are drawn to stay distinct (I l 1, O 0) at small sizes and for low vision. Plain and sturdy.

- Headings and body: Atkinson Hyperlegible Next (weight 200–800, with italic).
- Code: Atkinson Hyperlegible Mono (weight 200–800).
- Licences: OFL 1.1 (Atkinson Hyperlegible Next and Mono Project Authors).
- Weight: 51 KB, 87 KB with italic. The lightest option.

### Bricolage (`bricolage`)

A quirky, ink-trapped display grotesque for headings over a neat grotesque body. Contemporary and lively.

- Headings: Bricolage Grotesque (optical size 12–96, weight 200–800); the optical size follows the font size. Headings at 650, tracked `-0.02em`.
- Body: Instrument Sans (weight 400–700, with italic).
- Code: Geist Mono (weight 100–900).
- Licences: OFL 1.1 (Bricolage Grotesque, Instrument Sans and Geist Project Authors).
- Weight: 128 KB, 159 KB with italic.

### Nunito (`nunito`)

Soft, rounded headings over the matching unrounded sans for body text. The friendliest option, still crisp at small sizes.

- Headings: Nunito (weight 200–1000, with italic). Headings at 750.
- Body: Nunito Sans (weight 200–1000, with italic). Both faces run light, so medium is 600 and semibold 700.
- Code: Fira Code (weight 300–700).
- Licences: OFL 1.1 (Nunito, Nunito Sans and Fira Code Project Authors).
- Weight: 104 KB, 177 KB with italic.

## Adopting a typeface

1. Copy `assets/typefaces/<id>.css` and the `assets/fonts/<family>/` folders it references (with their `OFL.txt` files) into the project, keeping the `typefaces/` and `fonts/` folders side by side so the `../fonts/…` URLs resolve.
2. Load it after `tokens.css` and a palette, before `components.css`:

   ```html
   <link rel="stylesheet" href="gambol/tokens.css">
   <link rel="stylesheet" href="gambol/palettes/teal-paper.css">
   <link rel="stylesheet" href="gambol/typefaces/figtree.css">
   <link rel="stylesheet" href="gambol/components.css">
   ```

3. Use the tokens, never a font name, in the project's own CSS:

   ```css
   .project-title {
     font-family: var(--font-heading);
     font-weight: var(--font-weight-heading);
     font-variation-settings: var(--font-variation-heading);
     letter-spacing: var(--letter-spacing-heading);
   }
   ```

4. To preload the main body face and avoid a visible swap, add `<link rel="preload" href="gambol/fonts/<family>/<file>.woff2" as="font" type="font/woff2" crossorigin>` for the body file.

The fonts come from the Fontsource builds of the Google Fonts releases, unmodified. Keep each `OFL.txt` with its fonts when redistributing.
