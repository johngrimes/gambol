/*
 * Gambol switcher, version 0.4.0.
 * Author: John Grimes. MIT licence.
 *
 * Development aid for preview.html only: apps never load it. It renders
 * theme and density selects into every element with a data-gambol-switcher
 * attribute and keeps the choice in the URL hash, e.g.
 * #theme=dark&density=touch, so a combination can be bookmarked and shared.
 * Works from file://.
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

  function apply(state) {
    if (state.theme === "system") root.removeAttribute("data-theme");
    else root.setAttribute("data-theme", state.theme);
    if (state.density === "auto") root.removeAttribute("data-density");
    else root.setAttribute("data-density", state.density);

    for (const select of document.querySelectorAll("select[data-gambol-key]")) {
      select.value = state[select.dataset.gambolKey];
      const option = OPTIONS[select.dataset.gambolKey].find((o) => o.id === select.value);
      select.title = option ? option.description : "";
    }
  }

  /** Replaces the hash with one carrying the given change and applies it. */
  function set(key, value) {
    const state = { ...readHash(), [key]: value };
    const params = new URLSearchParams();
    for (const k of KEYS) params.set(k, state[k]);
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
      select.addEventListener("change", () => set(key, select.value));
      field.append(label, select);
      bar.append(field);
    }
    container.append(bar);
  }

  function start() {
    document.querySelectorAll("[data-gambol-switcher]").forEach(render);
    apply(readHash());
  }

  // Apply the hash before first paint where possible, then build the controls.
  apply(readHash());
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
  else start();
  addEventListener("hashchange", () => apply(readHash()));
})();
