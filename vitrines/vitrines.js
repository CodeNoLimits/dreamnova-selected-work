/* Langue dynamique EN / FR (détection ?lang=, localStorage, ou navigateur) sans rechargement */
(() => {
  const qs = new URLSearchParams(location.search).get("lang");
  const saved = localStorage.getItem("dn_vitrine_lang");
  const nav = (navigator.language || "en").toLowerCase().startsWith("fr") ? "fr" : "en";
  let lang = (qs === "en" || qs === "fr") ? qs : (saved === "en" || saved === "fr") ? saved : (document.documentElement.dataset.defaultLang || nav);

  function apply(next) {
    lang = next === "fr" ? "fr" : "en";
    document.documentElement.lang = lang;
    localStorage.setItem("dn_vitrine_lang", lang);
    document.querySelectorAll("[data-en]").forEach(el => {
      const val = el.getAttribute("data-" + lang);
      if (val !== null) el.innerHTML = val;
    });
    document.querySelectorAll("[data-href-en]").forEach(el => {
      const href = el.getAttribute("data-href-" + lang);
      if (href) el.setAttribute("href", href);
    });
    document.querySelectorAll(".lang-switch button").forEach(b => {
      b.classList.toggle("is-on", b.dataset.lang === lang);
      b.setAttribute("aria-pressed", b.dataset.lang === lang ? "true" : "false");
    });
  }

  document.addEventListener("click", e => {
    const btn = e.target.closest(".lang-switch button[data-lang]");
    if (btn) apply(btn.dataset.lang);
  });

  apply(lang);
})();
