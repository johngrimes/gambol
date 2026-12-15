/*
 * Gambol switcher, version 0.2.0.
 * Author: John Grimes. MIT licence.
 *
 * Development aid for preview.html, explorer.html and the explorer's
 * screens only: apps never load it. It renders palette, typeface, theme and
 * density selects into every element with a data-gambol-switcher attribute
 * and keeps the choice in the URL hash, e.g.
 * #palette=moss&typeface=nunito&theme=dark&density=touch, so a combination
 * can be bookmarked and shared between the pages. Links
 * marked data-gambol-carry-hash keep the current hash. Works from file://.
 *
 * The page must contain <link id="gambol-palette"> and
 * <link id="gambol-typeface"> elements whose href ends in "<id>.css".
 *
 * Follower mode: a page whose root is <html data-gambol-follower> (the
 * explorer's screen pages) renders no controls. It applies the hash on load
 * and again on every hashchange, so a parent page can restyle it by changing
 * only the hash of the iframe's location, without a reload.
 *
 * Whenever the choice changes, window receives a "gambol:change" event whose
 * detail is { state, hash }, e.g. { state: { palette: "moss", ... },
 * hash: "#palette=moss&..." }, where hash carries the four choices only.
 * window.gambolSwitcher exposes { options, read, set, hashFor } to pages
 * that offer more ways to choose, such as the explorer's overview cards.
 */

(() => {
  "use strict";

  const OPTIONS = {
    palette: [
      { id: "teal-paper", name: "Teal paper", description: "Paper neutrals, deep teal accent, gold highlight." },
      { id: "terracotta", name: "Terracotta", description: "Warm sand neutrals with a fired-clay accent." },
      { id: "moss", name: "Moss", description: "Stone neutrals with an olive-green accent." },
      { id: "plum", name: "Plum", description: "Warm greys with an aubergine accent." },
      { id: "harbour", name: "Harbour", description: "Cream neutrals with a warm indigo-blue accent." },
      { id: "coral", name: "Coral", description: "Blush neutrals with a coral-red accent." },
    ],
    typeface: [
      { id: "figtree", name: "Figtree", description: "Friendly geometric sans throughout, JetBrains Mono for code." },
      { id: "fraunces", name: "Fraunces", description: "Soft serif headings over Source Sans 3, Source Code Pro for code." },
      { id: "recursive", name: "Recursive", description: "Casual headings, linear body and mono from one variable family." },
      { id: "atkinson", name: "Atkinson Hyperlegible", description: "Hyperlegible Next for text, Hyperlegible Mono for code." },
      { id: "bricolage", name: "Bricolage", description: "Bricolage Grotesque headings, Instrument Sans body, Geist Mono." },
      { id: "nunito", name: "Nunito", description: "Rounded Nunito headings, Nunito Sans body, Fira Code." },
    ],
    theme: [
      { id: "system", name: "System", description: "Follow the operating system." },
      { id: "light", name: "Light", description: "Force the light theme." },
      { id: "dark", name: "Dark", description: "Force the dark theme." },
    ],
    density: [
      { id: "auto", name: "Auto", description: "Compact with a mouse, touch with a finger." },
      { id: "compact", name: "Compact", description: "Force the compact density." },
      { id: "touch", name: "Touch", description: "Force the touch density: 44px controls, 16px text." },
    ],
  };

  const LABELS = { palette: "Palette", typeface: "Typeface", theme: "Theme", density: "Density" };
  const KEYS = Object.keys(OPTIONS);
  const root = document.documentElement;

  function defaults() {
    const state = {};
    for (const key of KEYS) state[key] = OPTIONS[key][0].id;
    for (const key of ["palette", "typeface"]) {
      const link = document.getElementById(`gambol-${key}`);
      const match = link && link.getAttribute("href").match(/([\w-]+)\.css$/);
      if (match && OPTIONS[key].some((o) => o.id === match[1])) state[key] = match[1];
    }
    return state;
  }

  const initial = defaults();

  function readHash() {
    const params = new URLSearchParams(location.hash.slice(1));
    const state = { ...initial };
    for (const key of KEYS) {
      const value = params.get(key);
      if (value && OPTIONS[key].some((o) => o.id === value)) state[key] = value;
    }
    return state;
  }

  function hashFor(state) {
    const params = new URLSearchParams();
    for (const key of KEYS) params.set(key, state[key]);
    return `#${params}`;
  }

  function apply(state) {
    for (const key of ["palette", "typeface"]) {
      const link = document.getElementById(`gambol-${key}`);
      if (!link) continue;
      const href = link.getAttribute("href").replace(/[\w-]+\.css$/, `${state[key]}.css`);
      if (link.getAttribute("href") !== href) link.setAttribute("href", href);
    }
    if (state.theme === "system") root.removeAttribute("data-theme");
    else root.setAttribute("data-theme", state.theme);
    if (state.density === "auto") root.removeAttribute("data-density");
    else root.setAttribute("data-density", state.density);

    const hash = hashFor(state);
    for (const link of document.querySelectorAll("a[data-gambol-carry-hash]")) {
      link.setAttribute("href", link.getAttribute("href").split("#")[0] + hash);
    }
    for (const select of document.querySelectorAll("select[data-gambol-key]")) {
      select.value = state[select.dataset.gambolKey];
      const option = OPTIONS[select.dataset.gambolKey].find((o) => o.id === select.value);
      select.title = option ? option.description : "";
    }
    dispatchEvent(new CustomEvent("gambol:change", { detail: { state, hash } }));
  }

  /**
   * Replaces the hash with one carrying the given changes and applies it.
   * Keys other than the four choices (a page's own state, such as the
   * explorer's screen) are kept in the hash too; null removes one.
   */
  function set(changes) {
    const params = new URLSearchParams(location.hash.slice(1));
    const state = readHash();
    for (const [key, value] of Object.entries(changes)) {
      if (KEYS.includes(key)) state[key] = value;
      else if (value === null) params.delete(key);
      else params.set(key, value);
    }
    for (const key of KEYS) params.set(key, state[key]);
    history.replaceState(null, "", `${location.pathname}${location.search}#${params}`);
    apply(state);
  }

  function render(container, index) {
    container.replaceChildren();
    const bar = document.createElement("div");
    bar.className = "gambol-cluster";
    bar.setAttribute("role", "group");
    bar.setAttribute("aria-label", "Look");
    for (const key of KEYS) {
      const id = `gambol-switcher-${index}-${key}`;
      const field = document.createElement("div");
      field.className = "gambol-field";
      const label = document.createElement("label");
      label.className = "gambol-hint";
      label.htmlFor = id;
      label.textContent = LABELS[key];
      const select = document.createElement("select");
      select.className = "gambol-input gambol-input-sm";
      select.id = id;
      select.dataset.gambolKey = key;
      for (const option of OPTIONS[key]) {
        const element = document.createElement("option");
        element.value = option.id;
        element.textContent = option.name;
        element.title = option.description;
        select.append(element);
      }
      select.addEventListener("change", () => set({ [key]: select.value }));
      field.append(label, select);
      bar.append(field);
    }
    container.append(bar);
  }

  function start() {
    if (root.hasAttribute("data-gambol-follower")) return;
    document.querySelectorAll("[data-gambol-switcher]").forEach(render);
    apply(readHash());
  }

  // Apply the hash before first paint where possible, then build the controls.
  apply(readHash());
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
  else start();
  addEventListener("hashchange", () => apply(readHash()));

  window.gambolSwitcher = { options: OPTIONS, read: readHash, set, hashFor };
})();
