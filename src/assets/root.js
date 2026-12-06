/* Root page: open the remembered language, else the browser language, else Kazakh (FR-09). */
(function () {
  "use strict";
  var langs = ["kk", "ru", "en"], pick = null;
  try { pick = localStorage.getItem("lang"); } catch (e) { /* storage blocked */ }
  if (langs.indexOf(pick) < 0) {
    var prefs = navigator.languages || [navigator.language || ""];
    for (var i = 0; i < prefs.length && langs.indexOf(pick) < 0; i++) {
      pick = String(prefs[i]).slice(0, 2).toLowerCase();
    }
  }
  if (langs.indexOf(pick) < 0) pick = "kk";
  location.replace(pick + "/index.html");
})();
