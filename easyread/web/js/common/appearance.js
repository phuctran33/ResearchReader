/* Shared appearance preferences. Load before the page paints. */
window.PR = window.PR || {};
(function (PR) {
  "use strict";
  const key = "easyread-appearance";
  const choices = {
    accent: ["green", "blue", "violet", "amber", "slate"],
    appBackground: ["forest", "graphite", "blue-gray", "sand"],
    readingBackground: ["default", "warm", "neutral"],
    libraryDensity: ["standard", "compact", "comfortable"],
  };

  function normalize(values) {
    return Object.fromEntries(Object.entries(choices).map(([name, options]) => [
      name, options.includes(values?.[name]) ? values[name] : options[0],
    ]));
  }

  function readCache() {
    try { return normalize(JSON.parse(localStorage.getItem(key))); }
    catch { return normalize(); }
  }

  function apply(values) {
    Object.assign(document.documentElement.dataset, normalize(values));
  }

  let saved = readCache();
  apply(saved);
  PR.appearance = {
    values: () => ({ ...saved }),
    preview: apply,
    restore: () => apply(saved),
    update(values) {
      saved = normalize(values);
      try { localStorage.setItem(key, JSON.stringify(saved)); } catch { /* storage unavailable */ }
      apply(saved);
    },
  };
  window.addEventListener("storage", (event) => {
    if (event.key === key || event.key === null) {
      saved = readCache();
      apply(saved);
    }
  });
})(window.PR);
