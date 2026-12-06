/* Nurila Ongarova — small progressive enhancements.
   The site works without this file: navigation and language links are plain HTML. */
(function () {
  "use strict";

  // 1. Remember the chosen language (used by the root redirect, FR-09).
  var lang = document.documentElement.lang;
  function saveLang(value) {
    try { localStorage.setItem("lang", value); } catch (e) { /* storage blocked: ignore */ }
  }
  saveLang(lang);
  document.querySelectorAll("a[data-lang]").forEach(function (link) {
    link.addEventListener("click", function () { saveLang(link.getAttribute("data-lang")); });
  });

  // 2. Mobile menu (AC-05).
  var toggle = document.querySelector(".menu-toggle");
  var nav = document.getElementById("site-nav");
  if (toggle && nav) {
    function setOpen(open) {
      toggle.setAttribute("aria-expanded", String(open));
      nav.classList.toggle("is-open", open);
    }
    toggle.addEventListener("click", function () {
      setOpen(toggle.getAttribute("aria-expanded") !== "true");
    });
    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") {
        setOpen(false);
        toggle.focus();
      }
    });
  }

  // 3. Reveal-on-scroll animation; disabled if motion is reduced or the API is missing.
  var items = document.querySelectorAll(".reveal");
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (reduce || !("IntersectionObserver" in window)) {
    items.forEach(function (el) { el.classList.add("is-visible"); });
    return;
  }
  var observer = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (entry.isIntersecting) {
        entry.target.classList.add("is-visible");
        observer.unobserve(entry.target);
      }
    });
  }, { rootMargin: "0px 0px -5% 0px", threshold: 0.05 });
  items.forEach(function (el) { observer.observe(el); });
})();
