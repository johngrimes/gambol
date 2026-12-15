# Gambol components

Every class in `assets/components.css`, with its markup, the states it
draws and, where a component needs script, the behaviour the app must
provide. `assets/preview.html` renders each one in every state. Page-level
layouts are in [layouts.md](layouts.md); which token does which job is in
[foundations.md](foundations.md).

Conventions that hold throughout:

- Classes start with `gambol-`. A modifier is a second class
  (`gambol-btn gambol-btn-primary`); a part is `gambol-<component>-<part>`.
- State comes from HTML, never from a state class: `:disabled`, `:checked`,
  `:indeterminate`, `aria-invalid`, `aria-current`, `aria-selected`,
  `aria-expanded`, `aria-pressed` (including `mixed`), `aria-checked`,
  `aria-busy`, `aria-sort`, `hidden`, `open`, and `data-state` where no ARIA
  attribute fits. Setting the attribute is what changes the look.
- Gambol ships no JavaScript. Where a component lists a behaviour contract,
  the app implements it.
- Icons are Lucide inline SVG:
  `<svg class="gambol-icon" aria-hidden="true"><use href="#lucide-x" /></svg>`.
  An icon-only control carries `aria-label`.
- Some parts take a custom property set inline by the app:
  `--gambol-depth` (nesting level), `--gambol-tint` (a user-chosen icon
  colour, e.g. `var(--color-category-3)`), `--gambol-swatch`,
  `--gambol-columns`, `--gambol-swipe` and `--gambol-sticky-top`.

## Base

`components.css` resets the box model and margins and styles bare elements
from tokens, so plain HTML already looks right: body text, `h1` to `h4`
(heading font, weight, variation and tracking), `p`, `a`, `small`, `strong`,
`code`, `kbd` (a nested `<kbd><kbd>⌘</kbd><kbd>K</kbd></kbd>` draws each
key), `pre`, `mark` (search highlight), `hr`, lists, `dl`, `blockquote`,
`::selection` and thin scrollbars. `[hidden]` always hides, whatever the
component's `display`. Every focusable element gets the focus ring on
`:focus-visible`. Interactive elements have `touch-action: manipulation` and
no tap highlight.

### Skip link

```html
<a class="gambol-skip-link" href="#main">Skip to content</a>
…
<main id="main" tabindex="-1">…</main>
```

First focusable element in `<body>`. Hidden until focused, then pinned to
the top start corner (inside the safe area).

### Visually hidden

`gambol-visually-hidden` hides content from sight but not from screen
readers: a label for an icon-only control, a table header for an actions
column, a fieldset legend that the layout makes obvious.

### Layout utilities

| Class | Does |
| --- | --- |
| `gambol-stack` | Vertical flex with `--space-4` between children |
| `gambol-row` | Horizontal flex, centred, no wrapping, `--space-2` gap |
| `gambol-cluster` | Horizontal flex that wraps, `--space-2` gap |
| `gambol-gap-sm` / `gambol-gap-lg` | Change the gap of any of the three to `--space-1` / `--space-6` |
| `gambol-push` | Pushes an item and those after it to the end of a row |
| `gambol-muted` | Muted text colour |
| `gambol-num` | Tabular figures; right-aligned inside a table |
| `gambol-truncate` | One line with an ellipsis |
| `gambol-hide-narrow` | Hidden below 48rem (e.g. a button's text, a secondary table column) |
| `gambol-hide-bar-narrow` | In a `gambol-topbar`: hidden when the bar itself is narrower than 48rem |
| `gambol-btn-label-narrow` | In a `gambol-topbar`: a labelled button that becomes icon-only when the bar is narrower than 48rem |
| `gambol-hide-wide` | Hidden above 48rem (e.g. stacked table lines, the phone tab bar) |

Space siblings with these containers rather than margins.

### Toolbar

```html
<div class="gambol-toolbar">
  <div class="gambol-input-group" role="search">…</div>
  <button class="gambol-btn" type="button">…<span class="gambol-hide-narrow">New folder</span></button>
  <label class="gambol-btn gambol-btn-primary gambol-file">…Upload<input type="file" multiple /></label>
</div>
```

A row of controls above content that wraps when it runs out of room. A
direct child with `role="search"` or the class `gambol-toolbar-grow` takes the
spare width (and wraps onto its own line before shrinking below
`--size-menu`); everything else keeps its natural size.

### Icon

```html
<svg class="gambol-icon" aria-hidden="true"><use href="#lucide-folder" /></svg>
```

`gambol-icon` is `--size-icon` with `--icon-stroke`; `gambol-icon-sm` is
`--size-icon-sm` for meta lines and chips; `gambol-icon-fill` fills the
shape (a set flag or star).

Icons draw in `currentColor`. To show a user-chosen colour (a perspective's
icon, a label's colour), use a category token: on a bare icon set
`style="color: var(--color-category-3)"`; where a component colours its own
icon (side nav item, rail item, icon tile, file tile, tree group header, top
bar title) set `style="--gambol-tint: var(--color-category-3)"` on that
component (or on the icon in a `gambol-topbar-title`), so its states keep
working. Category colours are only guaranteed 3:1 on canvas, surface and
subtle surface: use them for icons and marks, never for text.

## Buttons

```html
<button class="gambol-btn gambol-btn-primary" type="button">
  <svg class="gambol-icon" aria-hidden="true"><use href="#lucide-plus" /></svg>New folder
</button>
```

| Class | Use |
| --- | --- |
| `gambol-btn` | Default: surface fill, control border |
| `gambol-btn-primary` | The single most likely action (one per screen or dialog) |
| `gambol-btn-soft` | Accent-tinted secondary action |
| `gambol-btn-quiet` | No fill or border until hovered: toolbars, rows, icon buttons |
| `gambol-btn-danger` | Destructive confirmation |
| `gambol-btn-danger-quiet` | Destructive action that is not the focus (Remove, Revoke in a row) |
| `gambol-btn-link` | Looks like a link, behaves as a button (inline in text): `class="gambol-btn gambol-btn-link"` |
| `gambol-btn-flag` | A flag toggle: `aria-pressed="true"` turns the icon flag-coloured and filled |
| `gambol-btn-sm` / `gambol-btn-lg` | `--size-control-sm` / `--size-control-lg` |
| `gambol-btn-icon` | Square, icon only; needs `aria-label` |
| `gambol-btn-block` | Full width |

Every modifier, `gambol-btn-link` included, goes with `gambol-btn`; on its
own a modifier does nothing.

States: `:disabled` or `aria-disabled="true"` (keeps focus for a
tooltip that explains why); `aria-busy="true"` hides the label and shows a
spinner (keep the button's accessible name, and disable repeat submits);
`aria-pressed="true"` for a toggle, `aria-pressed="mixed"` (dashed) when a
multi-selection disagrees; `data-state="copied"` for a copy button that has
just copied (change its text to "Copied" too, then revert after about two
seconds). Every variant has hover (pointer only), pressed and focus styles.
A `<label>` or `<a>` can carry the classes.

### Button group

```html
<div class="gambol-btn-group" role="group" aria-label="History">
  <button class="gambol-btn" type="button">Undo</button>
  <button class="gambol-btn" type="button">Redo</button>
</div>
```

Joins adjacent buttons into one bar.

### Segmented control

```html
<div class="gambol-segmented" role="group" aria-label="Theme">
  <button type="button" aria-pressed="false">System</button>
  <button type="button" aria-pressed="true">Light</button>
  <button type="button" aria-pressed="false">Dark</button>
</div>
```

One of several values. The pressed button is raised onto the surface. When
no button is pressed (a multi-selection with differing values) the group's
border turns dashed; a button can also be `aria-pressed="mixed"` to say "some
of the selection has this value". `:disabled` options are allowed.
Behaviour: clicking a button sets it pressed and the others not pressed;
each button is a Tab stop.

### Floating action button

```html
<button class="gambol-fab" type="button" aria-label="Quick entry">
  <svg class="gambol-icon" aria-hidden="true"><use href="#lucide-plus" /></svg>
</button>
```

Fixed to the bottom end corner, clear of the safe area, with
`--shadow-raised`. On a phone with a visible `gambol-tabbar` it sits above
the tab bar. Add `gambol-hide-wide` if the desktop has a better place for
the action.

## Forms

### Field

```html
<div class="gambol-field">
  <label class="gambol-label" for="name">Folder name</label>
  <input class="gambol-input" id="name" type="text" aria-describedby="name-hint name-error" aria-invalid="true" />
  <span class="gambol-hint" id="name-hint">Letters, numbers and spaces.</span>
  <span class="gambol-error" id="name-error"><svg class="gambol-icon" aria-hidden="true"><use href="#lucide-circle-alert" /></svg>Enter a name.</span>
</div>
```

`gambol-field` stacks label, control, hint and error. `gambol-label` is
the visible label, `gambol-hint` the help text, `gambol-error` the error
message. Set `aria-invalid="true"` on the control while the error shows and
point `aria-describedby` at both.

### Input

`gambol-input` styles `<input>` of every text-like type (text, search,
number, date, time, email, url), `<select>` (with a drawn chevron) and
`<textarea>`. `gambol-input-sm` is the toolbar size. States: `:disabled`,
`readonly` (subtle fill: a value to copy, not edit), `aria-invalid="true"`,
placeholder in muted text. At touch density the text is 16px so iOS does not
zoom.

### Input group

```html
<div class="gambol-input-group" role="search">
  <svg class="gambol-icon gambol-input-group-icon" aria-hidden="true"><use href="#lucide-search" /></svg>
  <input class="gambol-input" type="search" aria-label="Search files" />
  <button class="gambol-btn gambol-btn-quiet gambol-btn-icon gambol-btn-sm gambol-input-group-end" type="button" aria-label="Clear search">…</button>
</div>

<div class="gambol-input-group">
  <input class="gambol-input" type="text" value="https://…/s/6f2a9c" readonly aria-label="Share link" />
  <button class="gambol-btn" type="button">Copy</button>
</div>
```

`gambol-input-group-icon` sits inside the input at the start;
`gambol-input-group-end` is a small button inside the input at the end (show
the clear button only when there is a value). A plain `gambol-btn` after the
input joins on as an attached button: use it for copy, with
`data-state="copied"` after copying.

### Checkbox, radio and switch

```html
<label class="gambol-check"><input class="gambol-checkbox" type="checkbox" />Show inbox</label>
<label class="gambol-check"><input class="gambol-radio" type="radio" name="filter" />
  <span>Available<span class="gambol-hint">Actions you can do now.</span></span></label>
<label class="gambol-check"><input class="gambol-switch" type="checkbox" role="switch" />Keep sorted</label>
```

`gambol-checkbox`, `gambol-radio` and `gambol-switch` style native inputs
(the switch is a checkbox with `role="switch"`). `gambol-check` is the label
around one: the whole label is the hit area (`--size-control` tall), the box
lines up with the first line, and a `<span>` holding text plus a
`gambol-hint` stacks them. States: `:checked`, `:indeterminate` (set
`input.indeterminate = true` from script), `:disabled`, `aria-invalid`.

### Fieldset

```html
<fieldset class="gambol-fieldset">
  <legend>Show</legend>
  <label class="gambol-check">…</label>
</fieldset>
```

Groups checkboxes or radios under a legend, tighter than standalone checks.

### Field row

```html
<div class="gambol-field-row">
  <label class="gambol-field-row-label" for="due">Due</label>
  <input class="gambol-input" id="due" type="text" />
</div>
<div class="gambol-field-row">
  <span class="gambol-field-row-label">Added</span>
  <span class="gambol-field-row-value">3 December 2026</span>
</div>
```

A label column `--size-term` wide beside the control, for dense panels such
as the inspector. `gambol-field-row-value` is a read-only value in the
control column. The label lines up with the first line of the control, so a
control column holding several things (an input, its parse preview and a
row of "+1 day" buttons in a `gambol-field`) keeps the label beside the
input.

### Form row

```html
<form class="gambol-form-row">
  <div class="gambol-field"><label class="gambol-label" for="u">Username</label><input class="gambol-input" id="u" /></div>
  <div class="gambol-field"><label class="gambol-label" for="b">Bucket</label><input class="gambol-input" id="b" /></div>
  <button class="gambol-btn gambol-btn-primary" type="submit">Create invite</button>
</form>
```

Fields side by side. `gambol-field` children grow from `--size-menu` and
wrap; everything aligns to the bottom, so a submit button lines up with the
inputs. A hint or error under one field would push its input up, so put
messages for the row under the whole row instead. Below 48rem the row
stacks. Use it for
short inline forms and for two or three related fields (start and end,
number and unit) in a panel.

### Parse preview

```html
<input class="gambol-input" id="due" type="text" value="next fri 5pm" aria-describedby="due-parse" />
<output class="gambol-parse" id="due-parse" data-state="ok">Friday 25 December 2026, 5:00 pm</output>
```

The live interpretation of a natural-language field, under it.
`data-state="ok"` (muted) or `"error"` (danger, with
`aria-invalid="true"` on the input). Update it as the user types; it is an
`<output>` so screen readers hear changes politely.

### File input

```html
<label class="gambol-btn gambol-btn-primary gambol-file">
  <svg class="gambol-icon" aria-hidden="true"><use href="#lucide-upload" /></svg>Upload files
  <input type="file" multiple />
</label>
```

`gambol-file` on a button-styled label hides the native file input inside
it and moves its focus ring and disabled state onto the label.

### Drop zone

```html
<div class="gambol-dropzone" data-state="over">
  <svg class="gambol-icon" aria-hidden="true"><use href="#lucide-upload" /></svg>
  <span>Drop files here or</span>
  <label class="gambol-btn gambol-btn-sm gambol-file">Choose files<input type="file" multiple /></label>
</div>
```

A dashed area that accepts dropped files. `data-state="over"` while files
are dragged over it (set on `dragenter`/`dragover` when
`dataTransfer.types` includes `Files`, clear on `dragleave`/`drop`);
`data-state="disabled"` when it will not accept them. Always include a file
input so the action works without dragging.

### Character counter

```html
<span class="gambol-counter" id="label-count">13 / 64</span>
```

Beside or under a length-limited field (point `aria-describedby` at it).
`data-state="near"` (warning) close to the limit, `"over"` (danger) past it.

## Selection and choice

### Combobox

```html
<div class="gambol-combobox">
  <input class="gambol-input" type="text" role="combobox" aria-expanded="true"
         aria-controls="projects" aria-activedescendant="p-2" aria-autocomplete="list" />
  <div class="gambol-combobox-popup">
    <ul class="gambol-listbox" role="listbox" id="projects" aria-label="Projects">
      <li class="gambol-option" role="option" id="p-1" aria-selected="false">
        <svg class="gambol-icon" aria-hidden="true">…</svg><span><mark>Hom</mark>e maintenance</span>
        <span class="gambol-option-meta">Personal</span>
      </li>
      <li class="gambol-option gambol-option-create" role="option" id="p-2" aria-selected="true">
        <svg class="gambol-icon" aria-hidden="true">…</svg><span>Create “hom”</span>
      </li>
    </ul>
    <p class="gambol-listbox-empty" role="status">No matches</p>
  </div>
</div>
```

`gambol-combobox` positions `gambol-combobox-popup` under its input.
`gambol-listbox` is the option list (also used without a popup, as in the
command palette); `gambol-option` is one option, highlighted when
`aria-selected="true"`; `gambol-option-meta` is a right-aligned type or
group label; `gambol-option-create` is the "Create …" option offered when
nothing matches exactly; `gambol-listbox-empty` is the "No matches" message.
Wrap matched characters in `<mark>`. `aria-disabled="true"` dims an option.

Behaviour: typing filters and opens the popup (`aria-expanded="true"`);
Down and Up move the highlight, updating `aria-activedescendant` on the
input and `aria-selected` on the options (focus stays in the input); Enter
picks the highlighted option; Escape closes the popup, or clears the input
if it is already closed; clicking an option picks it. Remove the popup with
`hidden` when closed.

### Chip

```html
<span class="gambol-chip gambol-chip-accent"><span>errands</span>
  <button class="gambol-chip-remove" type="button" aria-label="Remove tag errands">
    <svg class="gambol-icon" aria-hidden="true"><use href="#lucide-x" /></svg>
  </button>
</span>
```

A compact pill for a tag, a picked value or a filter. `gambol-chip` is
neutral; `gambol-chip-accent` is a tag pill; `gambol-chip-partial` (dashed)
marks a value only some of a multi-selection has. `gambol-chip-remove` is
the remove or clear button (its hit area extends past the pill). A chip can
be an `<a>` or `<button>` (a linked project) and can hold a leading
`gambol-icon-sm`. Long text truncates.

A chip that both links and can be removed holds the link inside it, so the
two stay separate controls:

```html
<span class="gambol-chip"><svg class="gambol-icon gambol-icon-sm" aria-hidden="true">…</svg>
  <a href="/projects/garden">Garden</a>
  <button class="gambol-chip-remove" type="button" aria-label="Clear project Garden">…</button>
</span>
```

The link inherits the chip's colour, underlines on hover and has the focus
ring; its hit area is extended to `--size-control-sm` tall.

### Swatch picker

```html
<fieldset class="gambol-swatches">
  <legend class="gambol-visually-hidden">Colour</legend>
  <input class="gambol-swatch" type="radio" name="colour" aria-label="Colour 1"
         style="--gambol-swatch: var(--color-category-1)" />
  …
</fieldset>
```

A radio group of colour circles. `gambol-swatch` is a native radio drawn in
`--gambol-swatch` (use the category tokens); the checked one gets a ring and
a check. Name each colour with `aria-label`. Arrow keys move between them
natively.

### Icon picker

```html
<fieldset class="gambol-tiles">
  <legend class="gambol-visually-hidden">Icon</legend>
  <label class="gambol-tile"><input type="radio" name="icon" aria-label="Inbox" />
    <svg class="gambol-icon" aria-hidden="true"><use href="#lucide-inbox" /></svg></label>
  …
</fieldset>
```

A radio group of square tiles. `gambol-tile` wraps a native radio (invisible
but focusable over the tile) and an icon; the checked tile turns accent.
`--gambol-tint` colours a tile's icon.

### Toggle grid

```html
<div class="gambol-toggle-grid gambol-toggle-grid-round" role="group" aria-label="On these days">
  <button type="button" aria-pressed="true" aria-label="Monday">M</button>
  …
</div>
<div class="gambol-toggle-grid" role="group" aria-label="In these months" style="--gambol-columns: 6">…</div>
```

A grid of `aria-pressed` toggle buttons for picking several of a set: days
of the month (default 7 columns), months (`--gambol-columns: 6`).
`gambol-toggle-grid-round` makes round buttons, as for weekday initials;
give each an `aria-label` with the full name.

## Feedback

### Alert

```html
<div class="gambol-alert gambol-alert-danger" role="alert">
  <svg class="gambol-icon" aria-hidden="true"><use href="#lucide-circle-alert" /></svg>
  <div class="gambol-alert-body">
    <span class="gambol-alert-title">The folder could not be loaded</span>
    The server did not respond.
    <div class="gambol-alert-actions"><button class="gambol-btn gambol-btn-sm" type="button">Retry</button></div>
  </div>
  <button class="gambol-alert-dismiss" type="button" aria-label="Dismiss">…</button>
</div>
```

An inline message in the content. Tone: neutral (no modifier),
`gambol-alert-info`, `gambol-alert-success`, `gambol-alert-warning`,
`gambol-alert-danger`. Parts: `gambol-alert-body`, `gambol-alert-title`,
`gambol-alert-actions`, `gambol-alert-dismiss`. Use `role="alert"` for an
error that needs attention now and `role="status"` for anything else; render
the container before inserting text so it is announced. Pair the tone with
an icon and words.

An empty live region waiting for a message (`<div role="alert"></div>`,
`role="status"` or `aria-live`) adds no gap inside `gambol-stack`,
`gambol-card-body`, `gambol-auth-panel`, `gambol-dialog-body`, `gambol-page`,
`gambol-panel` or `gambol-field`: while `:empty` it is `display: contents`,
which keeps it announced when text arrives. Render it with no whitespace
inside.

### Banner

```html
<div class="gambol-banner gambol-banner-warning" role="region" aria-label="Time zone">
  <svg class="gambol-icon" aria-hidden="true">…</svg>
  <span class="gambol-banner-text">This device is in Australia/Perth but your settings use Australia/Brisbane.</span>
  <div class="gambol-banner-actions">
    <button class="gambol-btn gambol-btn-sm" type="button">Use Australia/Perth</button>
    <button class="gambol-btn gambol-btn-sm gambol-btn-quiet" type="button">Keep</button>
  </div>
</div>
```

A full-width strip above the page content for a condition that affects the
whole app. Tones: neutral, `gambol-banner-info`, `gambol-banner-warning`,
`gambol-banner-danger`. Parts: `gambol-banner-text`, `gambol-banner-actions`;
a `gambol-alert-dismiss` button can close it. It pads for the left and right
safe areas.

### Toast

```html
<div class="gambol-toasts" role="status" aria-live="polite">
  <div class="gambol-toast">
    <span class="gambol-toast-text">3 items completed</span>
    <button class="gambol-toast-action" type="button">Undo</button>
    <button class="gambol-toast-dismiss" type="button" aria-label="Dismiss">…</button>
  </div>
</div>
```

`gambol-toasts` is the fixed region (bottom end on wide screens, full width
at the bottom on a phone, above a visible `gambol-tabbar`, clear of the safe
area). Render it once, empty, at page load so additions are announced.
`gambol-toast` is inverse-coloured; `gambol-toast-danger` is for failures.
Parts: `gambol-toast-text`, `gambol-toast-action`, `gambol-toast-dismiss`.
Behaviour: keep at most about four; dismiss info toasts after about five
seconds and errors after about seven, but pause the timer while the pointer
is over the toast or focus is inside it; never put the only route to an
action in a toast.

### Badge

```html
<span class="gambol-badge gambol-badge-success">Claimed</span>
<span class="gambol-badge gambol-badge-count gambol-badge-solid gambol-badge-danger">12</span>
```

A short label or count. Tones: neutral, `gambol-badge-accent`,
`gambol-badge-success`, `gambol-badge-warning`, `gambol-badge-danger`,
`gambol-badge-info`. `gambol-badge-solid` turns any tone into a solid fill
(neutral solid is a dark "Shared" marker); `gambol-badge-outline` is an
outlined neutral (a fact such as a bucket name); `gambol-badge-count` is a
small round count with tabular figures.

### Status pill

```html
<span class="gambol-status-pill" role="status"><span class="gambol-status-pill-text">Saving…</span></span>
```

A persistent "something is happening" indicator with a pulsing dot, e.g.
in a page header while changes sync. Remove it (or empty the text) when done.
It shrinks when its row runs short of space, clipping the text but keeping
the dot; inside a `gambol-topbar` narrower than 48rem, or a
`gambol-page-actions` or `gambol-subbar` on a phone, it is always just the
dot. The text stays in the accessibility tree, so the change is still
announced.

### Live-status dot

```html
<span class="gambol-row"><span class="gambol-live-dot" data-state="running"></span>Running</span>
```

A small dot beside a word, for polled or background state:
`data-state="polling"` (accent, pulsing), `"running"` (info, pulsing),
`"idle"` (control grey), `"ok"` (success), `"error"` (danger). Always next
to text.

### Progress

```html
<label class="gambol-label" for="up">Uploading report.pdf… 64%</label>
<progress class="gambol-progress" id="up" max="100" value="64">64%</progress>
<progress class="gambol-progress" aria-label="Preparing"></progress>
```

`gambol-progress` on a native `<progress>`. With a `value` it is
determinate; without one it shows the indeterminate sweep.

### Spinner

```html
<div class="gambol-row" role="status"><span class="gambol-spinner" aria-hidden="true"></span>Loading…</div>
```

For waits under a few seconds where a skeleton would not fit. Always with
text, visible or `gambol-visually-hidden`.

### Skeleton

```html
<div class="gambol-stack gambol-gap-sm" role="status" aria-label="Loading">
  <div class="gambol-row"><span class="gambol-skeleton gambol-skeleton-circle"></span>
    <span class="gambol-skeleton" style="width: 60%"></span></div>
</div>
```

Placeholder bars that pulse while content loads, shaped like the rows they
stand for. `gambol-skeleton` is a text bar (set its width);
`gambol-skeleton-circle` is an icon or avatar placeholder.

### Empty state

```html
<div class="gambol-empty">
  <div class="gambol-empty-icon"><svg class="gambol-icon" aria-hidden="true">…</svg></div>
  <h3 class="gambol-empty-title">This folder is empty</h3>
  <p class="gambol-empty-text">Upload files or create a folder to get started.</p>
  <button class="gambol-btn gambol-btn-primary" type="button">Upload files</button>
</div>
```

What to show when a list has nothing in it. `gambol-empty-icon`,
`gambol-empty-title` and `gambol-empty-text` are optional; the action is any
button.

## Navigation

### Brand

```html
<a class="gambol-brand" href="/"><span class="gambol-brand-mark"><svg class="gambol-icon" aria-hidden="true">…</svg></span>JiveDrive</a>
```

`gambol-brand` is the app name in the heading font; `gambol-brand-mark` is
the accent tile holding the app's icon or logo. Used in the top bar, the
rail and (enlarged by `gambol-auth-brand`) on sign-in pages.

### Top bar

```html
<header class="gambol-topbar">
  <a class="gambol-brand" href="/">…</a>
  <span class="gambol-topbar-title">Files</span>
  <div class="gambol-topbar-actions">
    <a class="gambol-btn gambol-btn-quiet" href="/settings">…<span class="gambol-hide-narrow">Settings</span></a>
    <button class="gambol-btn gambol-btn-quiet" type="button">
      <span class="gambol-avatar gambol-avatar-sm" aria-hidden="true">AL</span><span class="gambol-hide-narrow">alice</span>
    </button>
  </div>
</header>
```

Sticky at the top, padded for the top and side safe areas.
`gambol-topbar-title` is the screen title (may be an `h1`) and truncates;
`gambol-topbar-actions` sits at the end. A leading icon in the title takes
`--gambol-tint` for a user-chosen colour. The title only gets the space the
actions leave, so it truncates first, down to a minimum (two controls wide,
or 30% of the bar); then a status pill shrinks to its dot. Beyond that the
bar never clips a control. The bar is a container query: `gambol-hide-bar-narrow`
hides an action, and `gambol-btn-label-narrow` turns a labelled button into its
icon, when the bar is narrower than 48rem. That is the case on a phone and on
a desktop whose main column sits between a sidebar and an inspector (at 1024px
that column is under 24rem). Mark every secondary action this way and repeat
it in the overflow menu, so it stays reachable at any width. Test the screen at
1024px and 1280px with both panes open, in compact and touch. Do not give the top bar a
`backdrop-filter`: it would trap the phone-sheet form of any popover inside
it.

### Section label

`gambol-section-label` is the small uppercase label over a group: sidebar
sections, panels, menu groups, shortcut groups. Put it on a heading element
when it heads content.

### Side nav

```html
<nav class="gambol-sidenav" aria-label="Projects">
  <ul class="gambol-sidenav-section">
    <li><a class="gambol-sidenav-item" href="/inbox" aria-current="page">
      <svg class="gambol-icon" aria-hidden="true">…</svg><span>Inbox</span><span class="gambol-sidenav-count">4</span></a></li>
  </ul>
  <div class="gambol-sidenav-section">
    <h3 class="gambol-section-label" id="folders">Folders</h3>
    <ul aria-labelledby="folders">
      <li><div class="gambol-sidenav-item">
        <button class="gambol-disclosure" type="button" aria-expanded="true" aria-label="Collapse Home">…</button>
        <a href="/folders/home">Home</a><span class="gambol-sidenav-count">12</span></div></li>
      <li><a class="gambol-sidenav-item" href="/projects/garden" style="--gambol-depth: 1">…<span>Garden</span></a></li>
    </ul>
  </div>
  <div class="gambol-sidenav-footer"><button class="gambol-btn gambol-btn-block" type="button">New</button></div>
</nav>
```

`gambol-sidenav` is the sidebar column on the canvas. `gambol-sidenav-section`
groups items: either a `<ul>` itself, or a wrapper holding a
`gambol-section-label` and a `<ul>`. `gambol-sidenav-item` is one row: a
link or button, or a `<div>` holding a `gambol-disclosure` and an unclassed
link when the row expands. `gambol-sidenav-count` is a trailing count.
`gambol-sidenav-footer` sticks to the bottom (a New button).

States: `aria-current="page"` (on the item or its link) for the current
place; `data-state="dimmed"` for an on-hold or inactive entry;
`--gambol-depth` (0 to 12) indents nested items; `--gambol-tint` colours the
icon; `data-drop="before" | "after" | "inside"` shows where a dragged item
will land.

### Disclosure

```html
<button class="gambol-disclosure" type="button" aria-expanded="false" aria-label="Expand Home">
  <svg class="gambol-icon" aria-hidden="true"><use href="#lucide-chevron-right" /></svg>
</button>
```

A chevron that points down when expanded: when it has
`aria-expanded="true"` itself, or sits in a `gambol-tree-row` with
`aria-expanded="true"`. It flips for right-to-left text.

### Icon rail

```html
<nav class="gambol-rail" aria-label="Perspectives">
  <a class="gambol-brand" href="/" aria-label="Home"><span class="gambol-brand-mark">…</span></a>
  <a class="gambol-rail-item" href="/inbox" aria-label="Inbox" aria-current="page">…</a>
  <div class="gambol-rail-end"><a class="gambol-rail-item" href="/settings" aria-label="Settings">…</a></div>
</nav>
```

The narrow vertical icon nav of a desktop workspace. `gambol-rail-item` is
an icon-only link (label it, and consider a `gambol-tooltip`); the current
one (`aria-current`) is raised on the surface and coloured by
`--gambol-tint` if set. `gambol-rail-end` pushes its items to the bottom.

### Bottom tab bar

```html
<nav class="gambol-tabbar" aria-label="Perspectives">
  <a class="gambol-tabbar-item" href="/inbox" aria-current="page"><svg class="gambol-icon" aria-hidden="true">…</svg><span>Inbox</span></a>
  …
  <button class="gambol-tabbar-item" type="button"><svg class="gambol-icon" aria-hidden="true">…</svg><span>More</span></button>
</nav>
```

The phone's primary navigation, fixed to the bottom with the bottom safe
area under it, hidden above 48rem. Up to five `gambol-tabbar-item`s; the last
is often a "More" button opening a sheet. The current item's icon sits in an
accent pill.

### Drawer

```html
<dialog class="gambol-drawer" aria-labelledby="drawer-title">
  <div class="gambol-dialog-header"><h2 class="gambol-dialog-title" id="drawer-title">Projects</h2>
    <button class="gambol-btn gambol-btn-quiet gambol-btn-icon" type="button" aria-label="Close sidebar">…</button></div>
  <div class="gambol-dialog-body"><nav class="gambol-sidenav" aria-label="Projects">…</nav></div>
</dialog>
```

A `<dialog>` that slides in from the start edge, full height. Use it for the
sidebar on a phone. Open with `showModal()`; behaviour as for the dialog.

### Breadcrumbs

```html
<nav class="gambol-breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/files" aria-label="Home">…</a></li>
    <li><a href="/files?p=holidays">Holidays</a><span class="gambol-badge">Shared by bob</span></li>
    <li><span aria-current="page">Photos</span></li>
  </ol>
</nav>
```

Wraps onto further lines rather than scrolling. Chevron separators are
drawn. The last crumb is `aria-current="page"`. A badge can follow a crumb.

### Tabs

```html
<div class="gambol-tabs" role="tablist" aria-label="Admin">
  <button class="gambol-tab" role="tab" type="button" aria-selected="true" aria-controls="p-invites" id="t-invites">Invites</button>
  <button class="gambol-tab" role="tab" type="button" aria-selected="false" tabindex="-1" aria-controls="p-users" id="t-users">Users</button>
</div>
<div role="tabpanel" id="p-invites" aria-labelledby="t-invites">…</div>
```

`gambol-tabs` scrolls sideways when the tabs do not fit (one of the few
things allowed to scroll sideways on a phone). `gambol-tab` with
`aria-selected="true"` gets the accent underline; links with
`aria-current="page"` work too, for tabs that navigate. Behaviour: Left and
Right move between tabs (roving `tabindex`), Home and End jump to the ends,
selecting follows focus; Tab moves into the panel.

### Pagination and Load more

```html
<nav class="gambol-pagination" aria-label="Pages">
  <button class="gambol-btn gambol-btn-quiet" type="button" aria-current="page">2</button>
</nav>
<div class="gambol-load-more"><button class="gambol-btn" type="button">Load more folders</button><span>Showing 100 of 240</span></div>
```

`gambol-pagination` centres page buttons and marks the current one.
`gambol-load-more` centres a "Load more" button and a count under a list.
After loading, keep focus on the button (or move it to the first new row).

## Overlays

### Dialog

```html
<dialog class="gambol-dialog" aria-labelledby="new-folder-title">
  <span class="gambol-sheet-handle"></span>
  <div class="gambol-dialog-header">
    <h2 class="gambol-dialog-title" id="new-folder-title">New folder</h2>
    <button class="gambol-btn gambol-btn-quiet gambol-btn-icon" type="button" aria-label="Close">…</button>
  </div>
  <div class="gambol-dialog-body">…</div>
  <div class="gambol-dialog-footer">
    <button class="gambol-btn" type="button">Cancel</button>
    <button class="gambol-btn gambol-btn-primary" type="submit">Create</button>
  </div>
</dialog>
```

Native `<dialog>` opened with `showModal()`, centred on a dimmed backdrop.
Parts: `gambol-dialog-header`, `gambol-dialog-title`, `gambol-dialog-body`
(scrolls if long), `gambol-dialog-footer` (actions at the end, primary
last). Variants: `gambol-dialog-wide` for lists and two-column content;
`role="alertdialog"` (narrower, no close button, the destructive
`gambol-btn-danger` in the footer) for confirmations; `gambol-dialog-full`
fills the screen on a phone, for editors such as quick entry. Below 48rem
every dialog becomes a bottom sheet with the safe area under its footer; a
`gambol-sheet-handle` inside shows only there.

Behaviour: `showModal()` traps focus and makes the page inert; move focus to
the first field (or, for an alertdialog, the least destructive button);
Escape closes (the native `cancel` event); a click on the backdrop may close
a non-destructive dialog; on close, return focus to the control that opened
it. Use `<form method="dialog">` for simple dismissals.

### Sheet

```html
<dialog class="gambol-sheet" aria-labelledby="more-title">
  <span class="gambol-sheet-handle"></span>
  <div class="gambol-dialog-header"><h2 class="gambol-dialog-title" id="more-title">All perspectives</h2></div>
  <div class="gambol-dialog-body">…</div>
</dialog>
```

A bottom sheet at every width (the phone "More" sheet). `gambol-sheet-handle`
is the grab bar. Uses the dialog parts and behaviour; swipe-down to dismiss
is optional app behaviour.

### Popover and menu

```html
<div class="gambol-anchor">
  <button class="gambol-btn gambol-btn-quiet gambol-btn-icon" type="button" aria-label="Row actions"
          aria-haspopup="menu" aria-expanded="true" aria-controls="row-menu">…</button>
  <div class="gambol-popover gambol-popover-end">
    <span class="gambol-sheet-handle"></span>
    <ul class="gambol-menu" role="menu" id="row-menu" aria-label="Row actions">
      <li class="gambol-menu-label" role="presentation">File</li>
      <li role="none"><button class="gambol-menu-item" role="menuitem" type="button">
        <svg class="gambol-icon" aria-hidden="true">…</svg><span>Download</span><kbd>D</kbd></button></li>
      <li role="none"><button class="gambol-menu-item" role="menuitemcheckbox" aria-checked="true" type="button">
        <svg class="gambol-icon gambol-menu-check" aria-hidden="true"><use href="#lucide-check" /></svg><span>Keep sorted</span></button></li>
      <li role="separator" class="gambol-menu-separator"></li>
      <li role="none"><button class="gambol-menu-item gambol-menu-item-danger" role="menuitem" type="button">…<span>Delete</span></button></li>
    </ul>
  </div>
</div>
```

`gambol-anchor` is the positioning wrapper (gambol does not use anchor
positioning or the `popover` attribute). `gambol-popover` opens below the
trigger aligned to its start; `gambol-popover-end` aligns it to the end
(triggers near the right edge); `gambol-popover-up` opens it upward (near
the bottom of the viewport: measure and flip in script);
`gambol-popover-wide` makes a padded `--size-popover` panel for a small form
(view options). Below 48rem every popover becomes a bottom sheet with a dim
behind it and shows its `gambol-sheet-handle`.

Menu parts: `gambol-menu` (the list), `gambol-menu-item` (icon, label in an
unclassed `<span>`, optional trailing `<kbd>` hint), `gambol-menu-item-danger`,
`gambol-menu-check` (the check icon of a `menuitemcheckbox` or
`menuitemradio`, visible when `aria-checked="true"`),
`gambol-menu-separator`, `gambol-menu-label` (an uppercase group label).
`aria-disabled="true"` disables an item but keeps it focusable.

Behaviour: the trigger toggles `hidden` on the popover and `aria-expanded`
on itself. For a `role="menu"`: open moves focus to the first item; Up and
Down move between items (roving focus), Home and End jump, typing a letter
jumps to the next item starting with it; Enter or Space activates and
closes; Escape closes and returns focus to the trigger; Tab closes. Close
on a pointer press outside. A popover holding a form instead is a
non-modal `role="dialog"`: Tab moves through it, Escape closes.

### Tooltip

```html
<span class="gambol-anchor">
  <button class="gambol-btn gambol-btn-icon" type="button" aria-label="Undo" aria-describedby="undo-tip">…</button>
  <span class="gambol-tooltip" role="tooltip" id="undo-tip">Undo <kbd>⌘Z</kbd></span>
</span>
```

A short hint shown, after `--duration-delay`, while the trigger is hovered
(with a pointer) or keyboard-focused. `gambol-tooltip` appears above;
`gambol-tooltip-below` puts it below (for top-bar buttons), and
`gambol-tooltip-end` aligns it to the trigger's end edge (for the last
control in a row, so it is not cut off at the column edge). It never holds
the only copy of information (the icon-only button already has its
`aria-label`) and never contains interactive content. Behaviour: Escape
hides a visible tooltip (set `hidden` until the pointer leaves or focus
moves); `data-state="open"` forces it visible. A `title` attribute is
acceptable for the full text of something truncated, but not instead of a
label: touch and keyboard users never see it.

### Keyboard shortcut sheet

```html
<div class="gambol-shortcuts">
  <section class="gambol-shortcuts-group" aria-labelledby="sc-global">
    <h3 class="gambol-section-label" id="sc-global">Global</h3>
    <dl>
      <div><dt>Quick open</dt><dd><kbd>O</kbd></dd></div>
      <div><dt>Undo</dt><dd><kbd><kbd>⌘</kbd><kbd>Z</kbd></kbd></dd></div>
    </dl>
  </section>
</div>
```

Groups of shortcuts in as many columns as fit, inside a
`gambol-dialog gambol-dialog-wide`. Opened by `?`; app shortcuts must not
fire while focus is in a text field.

### Command palette

```html
<dialog class="gambol-dialog gambol-command" aria-label="Quick open">
  <div class="gambol-command-search">
    <svg class="gambol-icon" aria-hidden="true">…</svg>
    <input type="search" role="combobox" aria-expanded="true" aria-controls="results" aria-activedescendant="r-1" aria-label="Search" />
  </div>
  <ul class="gambol-listbox" role="listbox" id="results" aria-label="Results">
    <li class="gambol-option" role="option" id="r-1" aria-selected="true">…<span><mark>Gar</mark>den</span>
      <span class="gambol-option-meta">Project</span></li>
  </ul>
  <div class="gambol-dialog-footer"><span><kbd>↑</kbd> <kbd>↓</kbd> to move, <kbd>Enter</kbd> to open</span></div>
</dialog>
```

A dialog placed high on wide screens, with a borderless search field
(`gambol-command-search`) over a results `gambol-listbox`. Behaviour as for
the combobox; Enter opens the highlighted result and closes the dialog;
show `gambol-listbox-empty` for no matches.

## Data display

### Card

```html
<article class="gambol-card" aria-labelledby="keys-title">
  <div class="gambol-card-header">
    <h2 class="gambol-card-title" id="keys-title">Sync keys</h2>
    <button class="gambol-btn gambol-btn-sm" type="button">New key</button>
    <p>Use these with rclone to sync a folder.</p>
  </div>
  <div class="gambol-card-body">…</div>
  <div class="gambol-card-footer">…</div>
</article>
```

A raised container (`--shadow-raised`) for a self-contained section such as
a settings group. `gambol-card-flat` drops the shadow. Parts:
`gambol-card-header` (title, optional action, optional description
paragraph), `gambol-card-title`, `gambol-card-body`, `gambol-card-footer`.

### Panel

```html
<section class="gambol-panel" aria-labelledby="dates">
  <div class="gambol-panel-header"><h3 class="gambol-section-label" id="dates">Dates</h3>
    <button class="gambol-btn gambol-btn-quiet gambol-btn-sm" type="button">Clear</button></div>
  …
</section>
```

A flat section separated by a bottom border, headed by a
`gambol-section-label`: inspector sections, sidebar groups.
`gambol-panel-header` puts the label and an action on one line.

### Key-value list

```html
<dl class="gambol-kv"><dt>Started</dt><dd>14 December 2026</dd><dt>Endpoint</dt><dd><code>https://…</code></dd></dl>
```

Muted terms beside their values; long values wrap anywhere.

### Table

```html
<div class="gambol-table-wrap">
  <table class="gambol-table" aria-label="Users">
    <thead><tr>
      <th scope="col" aria-sort="ascending"><button class="gambol-table-sort" type="button">Username</button></th>
      <th scope="col" class="gambol-hide-narrow">Prefix</th>
      <th scope="col" class="gambol-num" aria-sort="none"><button class="gambol-table-sort" type="button">Used</button></th>
    </tr></thead>
    <tbody>
      <tr aria-selected="true">
        <td>alice<div class="gambol-hide-wide gambol-muted"><small>users/alice/</small></div></td>
        <td class="gambol-hide-narrow"><code>users/alice/</code></td>
        <td class="gambol-num">12.4 GB</td>
      </tr>
    </tbody>
  </table>
</div>
```

`gambol-table-wrap` is the bordered container that scrolls sideways when a
table cannot fit; give it a `max-height` to make the sticky header stick
inside it (without one, header cells stick to the page only if the table
is not in a wrap). `gambol-table` has a sticky header row in the subtle
surface. `gambol-table-compact` tightens the cells. `gambol-num` on a cell
right-aligns tabular figures. A sortable column has `aria-sort` on its `th`
(`ascending`, `descending` or `none`) and a `gambol-table-sort` button
inside; clicking re-sorts and updates `aria-sort`. A selected row has
`aria-selected="true"`.

Responsive collapse: mark secondary columns (header and cells)
`gambol-hide-narrow`, and repeat their values as `gambol-hide-wide
gambol-muted` lines inside the primary cell, so below 48rem the table loses
columns instead of scrolling. Row action buttons can hide their text with
`gambol-hide-narrow` (keep an `aria-label`).

### List

```html
<ul class="gambol-list" aria-label="Files">
  <li class="gambol-list-item gambol-list-item-link">
    <span class="gambol-list-lead"><span class="gambol-file-tile" style="--gambol-tint: var(--color-category-2)">…</span></span>
    <div class="gambol-list-body">
      <a class="gambol-list-title" href="…">Holidays</a>
      <span class="gambol-list-meta"><span class="gambol-badge gambol-badge-solid">Shared</span>Modified 2 days ago</span>
    </div>
    <span class="gambol-list-trail">1.2 MB</span>
    <div class="gambol-list-actions"><button class="gambol-btn gambol-btn-quiet gambol-btn-icon" type="button" aria-label="Actions for Holidays">…</button></div>
  </li>
</ul>
```

Rows of a file browser, a recipients list or search sections.
`gambol-list-item` is a row (`--size-row` minimum, divider below); parts
are `gambol-list-lead` (icon, tile, thumbnail or avatar), `gambol-list-body`,
`gambol-list-title` (truncates), `gambol-list-meta` (muted second line),
`gambol-list-trail` (size or value, tabular) and `gambol-list-actions`.
`gambol-list-item-link` makes the whole row the title link's hit area, with
the focus ring on the row; actions stay separately clickable. State:
`aria-current="true"` (or `aria-selected="true"` on a `role="option"` row)
for the selected row. A mount or shared row is the same row with a badge in
the meta line and no actions.

File rows: `gambol-file-tile` is a tinted square holding a file-type icon
(`--gambol-tint` picks the tint, e.g. a category colour per type);
`gambol-thumb` is an image thumbnail (`<img class="gambol-thumb" alt="">`,
`loading="lazy"`).

### Search result

```html
<article class="gambol-result">
  <a class="gambol-result-title" href="…"><svg class="gambol-icon" aria-hidden="true">…</svg><span><mark>Invoice</mark>-2026-11.pdf</span></a>
  <span class="gambol-result-path">Home / Business / Invoices</span>
  <p class="gambol-result-snippet">…amount due on this <mark>invoice</mark> is $420.00…</p>
  <div class="gambol-result-badges"><span class="gambol-badge">Content match</span></div>
</article>
```

`gambol-result-title` (link with type icon), `gambol-result-path` (one line,
truncated), `gambol-result-snippet` (at most two lines) and
`gambol-result-badges`. Build marks as elements from the server's match
offsets; never inject HTML.

### Details

```html
<details class="gambol-details gambol-details-warning">
  <summary><svg class="gambol-icon" aria-hidden="true">…</svg>3 warnings</summary>
  <div class="gambol-details-body">…</div>
</details>
```

A styled native `<details>`: a bordered box whose `<summary>` has a chevron
that turns down when `open`, a hover and pressed fill and the focus ring.
`gambol-details-body` pads the revealed content. `gambol-details-warning`
and `gambol-details-danger` colour the summary and border for a disclosure
that carries a status (import warnings, errors). No script is needed;
Enter and Space toggle it natively.

### Stats

```html
<dl class="gambol-stats">
  <div><dt>Actions</dt><dd>1,204</dd></div>
  <div><dt>Projects</dt><dd>38</dd></div>
</dl>
```

A grid of small tiles, each a large tabular value over a muted label (the
`dd` is drawn above its `dt`, so the source order still reads label then
value). Tiles fill as many columns as fit.

### Code block

```html
<div class="gambol-code-block">
  <pre tabindex="0" aria-label="rclone configuration"><code>[jivedrive]
type = s3</code></pre>
  <button class="gambol-btn gambol-btn-sm gambol-code-copy" type="button">Copy</button>
</div>
```

A `pre` with a copy button (`gambol-code-copy`) in its top end corner; below
48rem the button moves above the block so it never covers code. Give
a `pre` that can scroll `tabindex="0"` so keyboard users can scroll it.

### One-time secret

```html
<section class="gambol-secret" aria-labelledby="secret-title">
  <h3 id="secret-title" tabindex="-1">Laptop backup</h3>
  <div class="gambol-alert gambol-alert-warning">…Copy the secret now. It will not be shown again.</div>
  <div class="gambol-secret-row"><span class="gambol-label">Secret access key</span><code>q9X2…</code>
    <button class="gambol-btn" type="button">Copy</button></div>
</section>
```

A panel for a credential shown once. `gambol-secret-row` is a label over a
selectable value with its own copy button. Behaviour: move focus to the
heading when the panel appears, so the warning is read first.

### Avatar

```html
<span class="gambol-avatar" aria-hidden="true">AL</span>
<span class="gambol-avatar gambol-avatar-sm"><img src="…" alt="" /></span>
```

Initials or an image in a circle. `gambol-avatar-sm` and `gambol-avatar-lg`
size it. Decorative when the name is shown beside it.

### Kbd

`gambol-kbd` styles a key outside a bare `<kbd>` (e.g. a `<span>`); a bare
`<kbd>` already looks the same.

### Divider

`<hr class="gambol-divider">` is a horizontal rule with spacing;
`gambol-divider gambol-divider-vertical` (with `role="separator"
aria-orientation="vertical"`) separates items in a row.

### Calendar

```html
<table class="gambol-calendar" role="grid" aria-label="December 2026">
  <thead><tr><th scope="col" abbr="Monday">M</th>…</tr></thead>
  <tbody><tr>
    <td class="gambol-calendar-day" role="gridcell" aria-current="date" aria-selected="false" tabindex="-1">
      <span class="gambol-calendar-date">15</span>
      <span class="gambol-badge gambol-badge-count gambol-badge-solid gambol-badge-danger">3</span></td>
    …
  </tr></tbody>
</table>
```

A month grid with a count per day. `gambol-calendar-day` is a cell and
`gambol-calendar-date` its day number; follow it with a
`gambol-badge-count` (solid danger for overdue, solid warning for due soon,
neutral otherwise). States: `aria-current="date"` (today, ringed),
`aria-selected="true"` (accent fill), `data-state="outside"` (a day of the
neighbouring month, muted), `aria-disabled="true"` (not selectable).

Behaviour (grid pattern): one cell has `tabindex="0"`; arrow keys move by day
and week, Page Up and Page Down by month, Home and End to the week's ends;
Enter or Space selects. Put month navigation buttons above the grid.

### Day strip

```html
<nav class="gambol-daystrip" aria-label="Days">
  <button class="gambol-daystrip-day" type="button" aria-pressed="true">
    <span class="gambol-daystrip-weekday">Tue</span><span class="gambol-daystrip-date">15</span>
    <span class="gambol-badge gambol-badge-count gambol-badge-solid gambol-badge-danger">3</span>
  </button>
</nav>
```

A row of day pills that scrolls sideways (snapping) on narrow screens.
`gambol-daystrip-day` is a pill (pressed: accent fill); parts
`gambol-daystrip-weekday` and `gambol-daystrip-date`. A pill with only a
weekday label serves for "Past" or "Future". Scroll the pressed day into view
when it changes.

### Consent card

```html
<article class="gambol-card gambol-consent" aria-labelledby="consent-title">
  <div class="gambol-card-body">
    <div class="gambol-consent-app"><span class="gambol-avatar gambol-avatar-lg">…</span>
      <div><h3 id="consent-title">Claude wants to access your JiveDrive</h3><span class="gambol-muted"><small>Signed in as alice</small></span></div></div>
    <ul class="gambol-consent-list"><li><svg class="gambol-icon" aria-hidden="true">…</svg><span>Read your files</span></li></ul>
    <div class="gambol-alert gambol-alert-warning">…</div>
    <div class="gambol-consent-actions"><button class="gambol-btn" type="button">Deny</button>
      <button class="gambol-btn gambol-btn-primary" type="button">Allow</button></div>
  </div>
</article>
```

An authorisation request: `gambol-consent` limits the card to the auth
width and sizes a heading inside it (`h1` to `h3`, e.g. the page's only
`h1` on a consent page) to `--font-size-xl`; `gambol-consent-app` shows who is asking; `gambol-consent-list` lists
the capabilities with check icons; `gambol-consent-actions` puts Deny and
Allow side by side, stacking with Allow on top on a phone. Include a warning
alert when the app's identity is self-declared.

## Outline and tree

```html
<section aria-labelledby="g-home">
  <div class="gambol-tree-group"><svg class="gambol-icon" aria-hidden="true">…</svg><h3 id="g-home">Home</h3></div>
  <div class="gambol-tree" role="tree" aria-multiselectable="true" aria-labelledby="g-home">
    <div class="gambol-tree-row" role="treeitem" aria-level="1" aria-expanded="true" aria-selected="false" tabindex="0" style="--gambol-depth: 0">
      <div class="gambol-tree-content">
        <button class="gambol-disclosure" type="button" tabindex="-1" aria-label="Collapse">…</button>
        <button class="gambol-mark gambol-mark-square" type="button" role="checkbox" aria-checked="false" data-state="available" tabindex="-1" aria-label="Complete Renovation"></button>
        <div class="gambol-tree-body">
          <span class="gambol-tree-title gambol-tree-title-strong">Renovation</span>
          <span class="gambol-tree-meta">
            <span class="gambol-truncate">Home</span>
            <span class="gambol-chip gambol-chip-accent"><span>calls</span></span>
            <span class="gambol-date-chip gambol-date-chip-overdue">…Yesterday</span>
            <span><svg class="gambol-icon gambol-icon-sm" aria-hidden="true">…</svg>2</span>
          </span>
        </div>
        <div class="gambol-tree-actions">
          <button class="gambol-btn gambol-btn-quiet gambol-btn-icon gambol-btn-sm gambol-btn-flag" type="button" tabindex="-1" aria-pressed="false" aria-label="Flag">…</button>
        </div>
      </div>
    </div>
  </div>
</section>
```

The outliner. Rows are rendered flat (siblings in order) with `aria-level`;
`--gambol-depth` (the level minus one, capped at 12 in CSS) sets the indent.

- `gambol-tree`: the `role="tree"` container (`aria-multiselectable="true"`
  when several rows can be selected).
- `gambol-tree-row`: a `role="treeitem"`, `--size-row` tall at minimum,
  with a divider. `gambol-tree-content` holds everything visible and is what
  moves during a swipe.
- `gambol-disclosure` (see Navigation) at the row's indent; leaf rows omit it
  and keep the space.
- `gambol-mark`: the status mark (below).
- `gambol-tree-body`: title and meta. `gambol-tree-title` wraps;
  `gambol-tree-title-strong` for projects and folders. `gambol-tree-title-input`
  replaces the title while editing, in the same place and size.
- `gambol-tree-meta`: the muted second line: a project label (in
  `gambol-truncate`), tag chips, date chips, and small icons with counts in
  unclassed spans.
- `gambol-tree-actions`: trailing buttons. With a mouse they appear when the
  row is hovered, focused or selected (a pressed flag stays visible); under
  `(hover: none)` they are always visible.
- `gambol-tree-grip`: the reorder handle (add to a quiet icon button) shown in
  reorder mode; it sets `touch-action: none` so a drag does not scroll.
- `gambol-tree-group`: a sticky group header (blurred translucent canvas
  where supported, solid otherwise). Put it before its tree, outside
  `role="tree"`, e.g. both inside a `<section>`. `--gambol-sticky-top` offsets
  it below another sticky bar.

States on the row:

| Attribute | Look |
| --- | --- |
| `aria-selected="true"` | Selected fill; several rows may be selected |
| focused (selected or not) | Focus ring inside the row; a selected row keeps the same selected fill, so muted meta text stays readable |
| `aria-expanded="true"` / `"false"` | Disclosure points down / to the side |
| `data-state="completed"` or `"dropped"` | Muted, struck-through title (kept in place until clean-up) |
| `data-state="dimmed"` | Muted title (on hold, deferred) |
| `data-state="blocked"` | Muted title |
| `data-state="leaving"` | Subtle background, muted title, and the mark and actions faded, while a clean-up removes it (text keeps full contrast); combine, e.g. `data-state="completed leaving"`, and remove the row after `--duration-medium` |
| `data-drop="before"` / `"after"` | Accent line above / below, starting at the row's indent |
| `data-drop="inside"` | Accent tint and ring: will become a child |
| `data-state="swiping"` | Turns off the snap-back transition while a finger drags |

Swipe actions:

```html
<div class="gambol-tree-row" role="treeitem" … data-state="swiping" style="--gambol-swipe: -8rem">
  <div class="gambol-tree-swipe" aria-hidden="true">
    <div class="gambol-tree-swipe-lead"><button type="button" tabindex="-1">…Complete</button></div>
    <div class="gambol-tree-swipe-trail">
      <button class="gambol-tree-swipe-flag" type="button" tabindex="-1">…Flag</button>
      <button class="gambol-tree-swipe-delete" type="button" tabindex="-1">…Delete</button>
    </div>
  </div>
  <div class="gambol-tree-content">…</div>
</div>
```

`gambol-tree-swipe` sits behind the content: `gambol-tree-swipe-lead` (the
accent complete action, revealed by swiping towards the end) and
`gambol-tree-swipe-trail` with `gambol-tree-swipe-flag` and
`gambol-tree-swipe-delete` (revealed by swiping towards the start). The app
sets `--gambol-swipe` (a length; negative moves the content towards the
start) and `data-state="swiping"` during the drag, then either commits
(past a threshold such as 88px for complete), holds the trail open at its
width, or resets `--gambol-swipe` to 0 and removes `swiping` so the row
springs back. Render the swipe layer only while swiping; it is
`aria-hidden` because every swipe action has a keyboard and menu
equivalent.

Behaviour (tree pattern, roving focus on rows): Up and Down move focus;
Right expands or moves to the first child, Left collapses or moves to the
parent; Home and End jump; Space toggles selection and Shift with Up or Down
or a click extends it, Ctrl or Cmd click adds; Enter starts editing the
title (Enter in the editor creates the next row, Escape stops, Tab and
Shift+Tab indent and outdent). Controls inside a row have `tabindex="-1"`
and are reached by pointer or by shortcut. In reorder mode drag by the grip
and show `data-drop` on the target; Escape cancels the drag.

## Status mark

```html
<button class="gambol-mark" type="button" role="checkbox" aria-checked="false" data-state="overdue" aria-label="Complete Book the electrician, overdue">
  <span class="gambol-mark-badge"><svg class="gambol-icon" aria-hidden="true"><use href="#lucide-repeat" /></svg></span>
</button>
```

The checkbox-like circle at the start of an outline row. The button is a
`--size-target` hit area (44px at touch density); the mark drawn inside it is
`--size-mark`. `data-state` sets the look. Every ring colour has at least
3:1 contrast with the surface; some states also differ in shape, others only
in colour:

| `data-state` | Look | Distinguished by |
| --- | --- | --- |
| `available` (or none) | Plain control-grey ring | (the default) |
| `next` | Ring in the text colour: the next action | Colour only (darker ring) |
| `blocked` | Dashed ring | Shape |
| `repeating` | Dotted ring with an inner dot | Shape |
| `overdue` | Danger ring with a danger-tinted fill | Colour only |
| `due-soon` | Warning-text ring with a warning-tinted fill | Colour only |
| `flagged` | Flag-coloured ring | Colour only |
| `completed` | Accent fill with a check | Shape (fill and check) |
| `dropped` | Ring with a diagonal strike | Shape |

The colour-only states need another cue on the row, which the outline
already shows: a `gambol-date-chip-overdue` or `gambol-date-chip-soon` with
the date in words for `overdue` and `due-soon`, a filled flag button for
`flagged`, and the row's position (the first available action) for `next`.
Put the state in the mark's accessible name too, e.g.
`aria-label="Complete Book the electrician, overdue"`.

`gambol-mark-square` draws a rounded square instead, for projects and other
containers. `gambol-mark-badge` adds a small corner icon (e.g. repeat).
Keep `aria-checked` in step (`true` for completed). Behaviour: click or
Space toggles completion; announce the outcome (e.g. a toast with Undo).

## Date chip

```html
<span class="gambol-date-chip gambol-date-chip-overdue"><svg class="gambol-icon" aria-hidden="true"><use href="#lucide-clock" /></svg>3 days ago</span>
```

A small dated label in a meta line. Neutral by default;
`gambol-date-chip-soon` (warning) for due soon; `gambol-date-chip-overdue`
(danger); `gambol-date-chip-deferred` (dashed outline, with a calendar icon)
for a defer date; `gambol-date-chip-implied` (italic, lighter fill) for a date
inherited from a parent, combinable with the others. Use a clock icon for due
dates and a calendar icon for defer dates.

## Inspector

```html
<aside class="gambol-inspector" aria-label="Inspector">
  <div class="gambol-inspector-header">
    <span class="gambol-section-label">Action</span>
    <textarea class="gambol-inspector-title" rows="1" aria-label="Title">Book the electrician</textarea>
  </div>
  <section class="gambol-panel" aria-labelledby="i-dates">
    <h3 class="gambol-section-label" id="i-dates">Dates</h3>
    <div class="gambol-field-row">…</div>
  </section>
</aside>
```

The detail panel for the selection. `gambol-inspector-header` holds the kind
label and `gambol-inspector-title`, a title field that looks like text until
hovered or focused (it grows with its content where `field-sizing` is
supported; commit on blur or Enter, revert on Escape). Sections are
`gambol-panel`s of `gambol-field-row`s; read-only rows use
`gambol-field-row-value`. With several items selected the header holds an
`h2` such as "3 items selected", and controls show mixed values: a
segmented control with nothing pressed, a toggle with `aria-pressed="mixed"`,
`gambol-chip-partial` chips, inputs with the placeholder "Multiple values".
`gambol-inspector-empty` is the "No selection" message.
