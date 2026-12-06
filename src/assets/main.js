/* Nurila Ongarova — small progressive enhancements.
   Loaded in <head> without defer so the "js" class is set before the first paint
   (no flash of the open mobile menu). If this file fails to load, the class is never
   set and the page stays in its fully visible no-JS layout (review finding R-02). */
document.documentElement.className = document.documentElement.className.replace("no-js", "js");

// Theme: dark by default; the visitor's choice is remembered. Applied before first paint.
(function () {
  var theme = null;
  try { theme = localStorage.getItem("theme"); } catch (e) { /* storage blocked */ }
  if (theme === "light") document.documentElement.setAttribute("data-theme", "light");
})();

document.addEventListener("DOMContentLoaded", function () {
  "use strict";

  // 1. Remember the chosen language (used by the root redirect, FR-09).
  var lang = document.documentElement.lang;
  function saveLang(value) {
    try { localStorage.setItem("lang", value); } catch (e) { /* storage blocked: ignore */ }
  }
  saveLang(lang);
  Array.prototype.forEach.call(document.querySelectorAll("a[data-lang]"), function (link) {
    link.addEventListener("click", function () { saveLang(link.getAttribute("data-lang")); });
  });

  // Theme switch button.
  var themeBtn = document.querySelector(".theme-toggle");
  if (themeBtn) {
    var syncTheme = function () {
      var light = document.documentElement.getAttribute("data-theme") === "light";
      themeBtn.setAttribute("aria-pressed", String(light));
      var label = themeBtn.getAttribute(light ? "data-label-dark" : "data-label-light");
      themeBtn.setAttribute("aria-label", label);
      themeBtn.setAttribute("title", label);
    };
    syncTheme();
    themeBtn.addEventListener("click", function () {
      var light = document.documentElement.getAttribute("data-theme") !== "light";
      if (light) document.documentElement.setAttribute("data-theme", "light");
      else document.documentElement.removeAttribute("data-theme");
      try { localStorage.setItem("theme", light ? "light" : "dark"); } catch (e) { /* ignore */ }
      syncTheme();
    });
  }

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
    return; /* "reveal-on" is never added, so content is simply visible */
  }
  var observer = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (entry.isIntersecting) {
        entry.target.classList.add("is-visible");
        observer.unobserve(entry.target);
      }
    });
  }, { rootMargin: "0px 0px -5% 0px", threshold: 0.05 });
  document.documentElement.classList.add("reveal-on");
  Array.prototype.forEach.call(items, function (el) { observer.observe(el); });
});
