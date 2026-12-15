/*
 * Gambol switcher, version 0.3.0.
 * Author: John Grimes. MIT licence.
 *
 * Development aid for preview.html, explorer.html and the explorer's
 * screens only: apps never load it. It renders theme and density selects
 * into every element with a data-gambol-switcher attribute and keeps the
 * choice in the URL hash, e.g. #theme=dark&density=touch, so a combination
 * can be bookmarked and shared between the pages. Links marked
 * data-gambol-carry-hash keep the current hash. Works from file://.
 *
 * Follower mode: a page whose root is <html data-gambol-follower> (the
 * explorer's screen pages) renders no controls. It applies the hash on load
 * and again on every hashchange, so a parent page can restyle it by changing
 * only the hash of the iframe's location, without a reload.
 *
 * Whenever the choice changes, window receives a "gambol:change" event whose
 * detail is { state, hash }, e.g. { state: { theme: "dark", ... },
 * hash: "#theme=dark&density=auto" }, where hash carries the two choices
 * only. window.gambolSwitcher exposes { options, read, set, hashFor } to
 * pages that offer more ways to choose, such as the explorer's gallery.
 */

(() => {
  "use strict";

  const OPTIONS = {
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

  const LABELS = { theme: "Theme", density: "Density" };
  const KEYS = Object.keys(OPTIONS);
  const root = document.documentElement;

  function readHash() {
    const params = new URLSearchParams(location.hash.slice(1));
    const state = {};
    for (const key of KEYS) {
      const value = params.get(key);
      state[key] = OPTIONS[key].some((o) => o.id === value) ? value : OPTIONS[key][0].id;
    }
    return state;
  }

  function hashFor(state) {
    const params = new URLSearchParams();
    for (const key of KEYS) params.set(key, state[key]);
    return `#${params}`;
  }

  function apply(state) {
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
   * Keys other than the two choices (a page's own state, such as the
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
