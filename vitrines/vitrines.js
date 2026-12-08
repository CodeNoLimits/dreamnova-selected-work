/* Langue dynamique EN / FR + titre + formulaire de brief sans friction */
(() => {
  const qs = new URLSearchParams(location.search).get("lang");
  const saved = localStorage.getItem("dn_vitrine_lang");
  const nav = (navigator.language || "en").toLowerCase().startsWith("fr") ? "fr" : "en";
  let lang = (qs === "en" || qs === "fr") ? qs : (saved === "en" || saved === "fr") ? saved : (document.documentElement.dataset.defaultLang || nav);

  function apply(next) {
    lang = next === "fr" ? "fr" : "en";
    document.documentElement.lang = lang;
    localStorage.setItem("dn_vitrine_lang", lang);
    const titleVal = document.documentElement.getAttribute("data-title-" + lang);
    if (titleVal) document.title = titleVal;

    document.querySelectorAll("[data-en]").forEach(el => {
      const val = el.getAttribute("data-" + lang);
      if (val !== null) el.innerHTML = val;
    });
    document.querySelectorAll("[data-ph-en]").forEach(el => {
      const ph = el.getAttribute("data-ph-" + lang);
      if (ph !== null) el.setAttribute("placeholder", ph);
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

  document.querySelectorAll(".js-brief-form").forEach(form => {
    form.addEventListener("submit", e => {
      e.preventDefault();
      const fd = new FormData(form);
      const service = form.dataset.service || "DreamNova";
      const name = (fd.get("name") || "").toString().trim();
      const email = (fd.get("email") || "").toString().trim();
      const url = (fd.get("url") || "").toString().trim();
      const notes = (fd.get("notes") || "").toString().trim();
      const summary = [
        `[${service}]`,
        `Contact: ${name}`,
        `Email: ${email}`,
        url ? `URL: ${url}` : null,
        notes ? `Scope: ${notes}` : null
      ].filter(Boolean).join("\n");

      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(summary).catch(() => {});
      }

      const subject = encodeURIComponent(`${service} Brief — ${name || "New Project"}`);
      const body = encodeURIComponent(summary);
      const mailHref = `mailto:dreamaiultimate@gmail.com?subject=${subject}&body=${body}`;
      const statusBox = form.querySelector(".brief-status");
      if (statusBox) {
        statusBox.classList.add("is-visible");
        const mailLink = statusBox.querySelector(".js-brief-mail");
        if (mailLink) mailLink.setAttribute("href", mailHref);
      }
      window.location.href = mailHref;
    });
  });

  apply(lang);
})();
