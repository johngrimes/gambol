# Gambol layouts

Page-level arrangements of the components in [components.md](components.md).
The CSS is in `assets/components.css`; `assets/preview.html` shows each in a
scaled-down frame. Every layout:

- needs `<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">`
  so the safe-area tokens take effect (never `user-scalable=no` or
  `maximum-scale`);
- has one breakpoint, `@media (max-width: 48rem)`, below which it takes its
  phone form;
- keeps the page from scrolling sideways at 320px wide. Only a
  `gambol-table-wrap`, a `gambol-tabs` list and a `gambol-daystrip` may
  scroll sideways, inside themselves;
- starts with a `gambol-skip-link` to its `<main id="main" tabindex="-1">`.

## App shell with a top bar

For apps with a single column of content (jivedrive).

```html
<body>
  <a class="gambol-skip-link" href="#main">Skip to content</a>
  <div class="gambol-shell">
    <header class="gambol-topbar">
      <a class="gambol-brand" href="/"><span class="gambol-brand-mark">…</span>JiveDrive</a>
      <div class="gambol-topbar-actions">…</div>
    </header>
    <main class="gambol-shell-main" id="main" tabindex="-1">
      <div class="gambol-page">…</div>
    </main>
  </div>
</body>
```

`gambol-shell` is a full-height column; `gambol-shell-main` is the padded,
scrolling content area (padding includes the side and bottom safe areas).
A `gambol-banner` goes between the top bar and main. On a phone, buttons in
the top bar drop their text with `gambol-hide-narrow`.

## Three-pane workspace

For tools with navigation, a list and a detail panel (prana-bindu): an icon
rail, a sidebar, the main column and an inspector.

```html
<div class="gambol-workspace">
  <nav class="gambol-rail" aria-label="Perspectives">…</nav>
  <aside class="gambol-workspace-sidebar" aria-label="Projects">
    <nav class="gambol-sidenav" aria-label="Projects">…</nav>
  </aside>
  <main class="gambol-workspace-main" id="main" tabindex="-1">
    <header class="gambol-topbar">
      <button class="gambol-btn gambol-btn-quiet gambol-btn-icon" type="button" aria-label="Toggle sidebar">…</button>
      <h1 class="gambol-topbar-title">Renovation</h1>
      <span class="gambol-status-pill" role="status">Saving…</span>
      <div class="gambol-topbar-actions">…</div>
    </header>
    <section aria-labelledby="g1">…<div class="gambol-tree" role="tree">…</div></section>
  </main>
  <aside class="gambol-workspace-inspector" aria-label="Inspector" data-state="open">
    <div class="gambol-inspector">…</div>
  </aside>
  <nav class="gambol-tabbar" aria-label="Perspectives">…</nav>
  <button class="gambol-fab gambol-hide-wide" type="button" aria-label="Quick entry">…</button>
</div>
<dialog class="gambol-drawer" aria-label="Projects">…</dialog>
```

`gambol-workspace` is a full-height grid; each pane scrolls on its own.
The main column is a flex column that scrolls as a whole, so its direct
children keep their natural height (a `gambol-daystrip` or `gambol-subbar`
is never squashed); only a `gambol-list-detail` placed directly in it
stretches to fill the remaining height.
`gambol-workspace-sidebar` is `--size-sidenav` wide,
`gambol-workspace-main` takes the rest, `gambol-workspace-inspector` is
`--size-inspector` wide. Any pane may be left out (hide the sidebar or
inspector with `hidden` when the user toggles it). The main column's
`gambol-topbar` is the page header: toggle buttons, title, saving pill and
actions. Content inside main can be centred with a `gambol-page`.

Phone form, below 48rem:

- the rail and sidebar are hidden; the `gambol-tabbar` (hidden on wide
  screens) takes the rail's place, with a "More" item opening a
  `gambol-sheet`;
- the sidebar's contents open in a `gambol-drawer` from the sidebar toggle
  button (render the same nav in the drawer);
- the inspector is hidden unless it has `data-state="open"`, when it covers
  the screen as a full-screen sheet with the safe areas inside it. Give it a
  "Done" button that removes the attribute; Escape does the same; return
  focus to the row that opened it;
- the main column gets bottom padding for the tab bar, and the FAB and any
  toasts sit above the tab bar automatically.

## Sub-bar and footer bar

```html
<main class="gambol-workspace-main" id="main" tabindex="-1">
  <header class="gambol-topbar">…</header>
  <div class="gambol-subbar" role="region" aria-label="Review progress">
    <span class="gambol-toolbar-grow">3 of 12 left</span>
    <button class="gambol-btn gambol-btn-primary gambol-btn-sm gambol-hide-narrow" type="button">Mark reviewed</button>
  </div>
  …content…
  <div class="gambol-footerbar" role="group" aria-label="Review actions">
    <button class="gambol-btn gambol-btn-icon" type="button" aria-label="Previous project">…</button>
    <button class="gambol-btn gambol-btn-primary" type="button">Mark reviewed</button>
  </div>
</main>
```

`gambol-subbar` is a strip of status and actions under the top bar of a
main column (review progress, a filter summary). On wide screens it sticks
just below a preceding sticky `gambol-topbar`; below 48rem it scrolls away
with the content. `gambol-footerbar` is the phone's sticky bar of the main
actions at the bottom of the main column, hidden above 48rem (put the same
actions in the sub-bar or header there, hidden on phones with
`gambol-hide-narrow`). It sits above the tab bar, or above the bottom safe
area when there is no tab bar; its labelled buttons share the width; icon-only buttons keep their size.

## Fixed things at the bottom of a phone screen

The tab bar, a footer bar, the FAB and toasts stack up rather than cover
each other. Each publishes its height on `:root` while present (`:has()`),
and the ones above add them up:

| Custom property | Set when | Read by |
| --- | --- | --- |
| `--gambol-bottom-chrome` | a visible `gambol-tabbar`, below 48rem | footer bar, FAB, toasts |
| `--gambol-footerbar-space` | a visible `gambol-footerbar`, below 48rem | FAB, toasts |
| `--gambol-fab-space` | a visible `gambol-fab` | toasts |

A project with its own fixed bottom bar sets the matching property (for
example `--gambol-bottom-chrome`) on `:root` itself; hide a component with
`hidden` rather than CSS so the `:has()` checks see it gone.

## List-detail

For a list whose items open in place (connected apps, settings sections, a
folder and a file preview).

```html
<div class="gambol-list-detail" data-state="detail">
  <div class="gambol-list-detail-list"><ul class="gambol-list">…</ul></div>
  <div class="gambol-list-detail-detail"><div class="gambol-page">…</div></div>
</div>
```

`gambol-list-detail-list` is `--size-list` wide and scrolls;
`gambol-list-detail-detail` takes the rest. Below 48rem one pane shows at a
time: the list, or the detail when the container has `data-state="detail"`.
Give the detail a back button on phones (`gambol-hide-wide`) that removes the
attribute and returns focus to the item. Mark the open item with
`aria-current="true"`.

## Page and page header

```html
<div class="gambol-page">
  <div class="gambol-page-header">
    <h1 class="gambol-page-title">Users</h1>
    <div class="gambol-page-actions">
      <span class="gambol-status-pill" role="status">Saving…</span>
      <button class="gambol-btn gambol-btn-primary" type="button">Invite</button>
      <div class="gambol-anchor">
        <button class="gambol-btn gambol-btn-icon" type="button" aria-label="More" aria-haspopup="menu" aria-expanded="false">…</button>
        <div class="gambol-popover gambol-popover-end" hidden>…</div>
      </div>
    </div>
    <p>Invite people and manage their storage.</p>
  </div>
  …
</div>
```

`gambol-page` is a centred column (`--size-content` plus padding) with
`--space-6` between its sections and safe-area padding; `gambol-page-narrow`
narrows it to `--size-measure` for forms and settings. `gambol-page-header`
puts `gambol-page-title` and `gambol-page-actions` on one line, wrapping on
a phone, with an optional description paragraph below. Keep one primary
action; put the rest in an overflow menu.

## Table page

A `gambol-page` with a `gambol-page-header`, an optional `gambol-toolbar`
(search and filters) and a `gambol-table-wrap` holding the table. Collapse secondary columns on phones with
`gambol-hide-narrow` cells and `gambol-hide-wide` stacked lines (see the
table in components.md) rather than relying on sideways scrolling. For long
lists add a `gambol-load-more` or `gambol-pagination` under the table.

## Settings and form page

```html
<div class="gambol-page gambol-page-narrow">
  <div class="gambol-page-header"><h1 class="gambol-page-title">Settings</h1></div>
  <section class="gambol-card" aria-labelledby="general">
    <div class="gambol-card-header"><h2 class="gambol-card-title" id="general">General</h2></div>
    <div class="gambol-card-body">…fields…</div>
  </section>
  <section class="gambol-card" aria-labelledby="import">…</section>
</div>
```

One `gambol-card` per group of settings, stacked in a narrow page. Inside,
use `gambol-field`s (or `gambol-field-row`s for dense groups). Save each
change as it is made and show a `gambol-status-pill`, or end the card with a
`gambol-card-footer` holding Save when changes must be committed together.

## Auth page

```html
<main class="gambol-auth" id="main" tabindex="-1">
  <div class="gambol-auth-panel">
    <div class="gambol-auth-brand"><span class="gambol-brand-mark">…</span><h1>JiveDrive</h1><p>Your files, everywhere.</p></div>
    <div class="gambol-card"><div class="gambol-card-body">
      <div class="gambol-alert gambol-alert-info" role="status">Waiting for your passkey…</div>
      <button class="gambol-btn gambol-btn-primary gambol-btn-lg gambol-btn-block" type="button">Sign in with passkey</button>
    </div></div>
  </div>
</main>
```

`gambol-auth` centres a `gambol-auth-panel` (`--size-auth` wide) on the
canvas, padded for the safe areas. `gambol-auth-brand` is the enlarged
brand mark, the app name as a hero `h1` and a tagline. The card holds one
primary action and a status region for progress and errors (create the alert
container before putting text in it). Consent pages use the same frame with a
`gambol-consent` card. Use `aria-busy="true"` on the button while waiting.

## Bottom tab bar and FAB on a phone

The tab bar and FAB are fixed to the screen. Anything a project fixes to the
bottom edge itself adds
`var(--gambol-bottom-chrome, var(--safe-bottom))` (see above). A scrolling container that can reach under the
tab bar needs bottom padding of the same amount (the workspace's main column
gets it automatically).
