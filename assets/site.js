(function () {
  "use strict";
  var sel = document.getElementById("f-sujet");
  var map = { punaises: "Punaises de lit", frelons: "Guêpes ou frelons", rongeurs: "Rats ou souris", cafards: "Cafards", diogene: "Nettoyage Diogène" };

  // Sujet présélectionné dans le formulaire
  function pick(k) { if (sel && map[k]) sel.value = map[k]; }
  pick(new URLSearchParams(location.search).get("sujet"));
  if (sel) document.querySelectorAll("[data-sujet]").forEach(function (a) {
    a.addEventListener("click", function (e) {
      e.preventDefault();
      pick(a.dataset.sujet);
      document.getElementById("devis").scrollIntoView();
      document.getElementById("f-nom").focus({ preventScroll: true });
    });
  });

  // Envoi du formulaire sans quitter la page
  var form = document.getElementById("devis");
  if (form && window.fetch) form.addEventListener("submit", function (e) {
    e.preventDefault();
    var out = form.querySelector(".form-s"), btn = form.querySelector("button");
    btn.disabled = true; out.className = "form-s"; out.textContent = "Envoi en cours…";
    fetch(form.action, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" } })
      .then(function (r) { return r.json(); })
      .then(function (d) {
        out.textContent = d.message; out.classList.add(d.ok ? "ok" : "ko");
        if (d.ok) { form.reset(); track("event", "generate_lead"); }
      })
      .catch(function () { out.textContent = "L’envoi a échoué. Appelez-nous au 07 45 89 03 02."; out.classList.add("ko"); })
      .then(function () { btn.disabled = false; });
  });

  // Mesure d’audience : chargée uniquement après accord
  var ga = document.currentScript && document.currentScript.dataset.ga, KEY = "hh-cookies", SIX = 15552e6;
  function track() { if (window.dataLayer && window.dataLayer.on) gtag.apply(null, arguments); }
  function gtag() { window.dataLayer.push(arguments); }
  function choice() { try { var c = JSON.parse(localStorage.getItem(KEY)); return c && Date.now() - c.t < SIX ? c.v : null; } catch (e) { return null; } }
  function startGa() {
    if (window.dataLayer) return;
    window.dataLayer = []; window.dataLayer.on = true;
    gtag("js", new Date()); gtag("config", ga);
    var s = document.createElement("script"); s.async = true; s.src = "https://www.googletagmanager.com/gtag/js?id=" + ga;
    document.head.appendChild(s);
  }
  function stopGa() {
    window["ga-disable-" + ga] = true;
    document.cookie.split("; ").forEach(function (c) {
      var n = c.split("=")[0];
      if (/^_ga/.test(n)) ["", "; domain=" + location.hostname, "; domain=." + location.hostname].forEach(function (d) { document.cookie = n + "=; Max-Age=0; path=/" + d; });
    });
  }
  function ask() {
    if (document.querySelector(".cookies")) return;
    var d = document.createElement("div");
    d.className = "cookies"; d.setAttribute("role", "region"); d.setAttribute("aria-label", "Cookies");
    d.innerHTML = '<p>Acceptez-vous la mesure d’audience Google Analytics\u00a0? Elle nous aide à améliorer le site. <a href="/politque-de-confidentialite">En savoir plus</a></p><div><button type="button" class="btn btn-line" data-v="non">Refuser</button><button type="button" class="btn btn-line" data-v="oui">Accepter</button></div>';
    d.addEventListener("click", function (e) {
      var v = e.target.dataset.v; if (!v) return;
      try { localStorage.setItem(KEY, JSON.stringify({ v: v, t: Date.now() })); } catch (x) {}
      d.remove(); if (v === "oui") { window["ga-disable-" + ga] = false; startGa(); } else stopGa();
    });
    document.body.appendChild(d);
  }
  if (ga) {
    var ch = choice(), again = document.querySelector(".cookie-link");
    if (ch === "oui") startGa(); else if (ch === null) ask();
    if (again) { again.hidden = false; again.addEventListener("click", ask); }
    document.addEventListener("click", function (e) { var a = e.target.closest('a[href^="tel:"]'); if (a) track("event", "appel_telephone"); });
  }

  // Menu mobile : se ferme après un clic ou avec Échap
  var menu = document.querySelector(".menu");
  if (menu) {
    menu.addEventListener("click", function (e) { if (e.target.closest("a")) menu.open = false; });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") menu.open = false; });
  }

  // Vidéo d’accueil : grand écran, connexion correcte, animations acceptées
  var v = document.querySelector(".hero-v"), b = document.querySelector(".hero-p"), c = navigator.connection || {};
  if (v && matchMedia("(min-width:1000px) and (prefers-reduced-motion:no-preference)").matches && !c.saveData && !/2g|3g/.test(c.effectiveType || ""))
    addEventListener("load", function () {
      setTimeout(function () {
        v.src = v.dataset.src;
        v.addEventListener("playing", function () { v.hidden = false; b.hidden = false; }, { once: true });
        v.hidden = false; v.style.opacity = 0;
        v.addEventListener("playing", function () { v.style.opacity = 1; }, { once: true });
        v.play().catch(function () { v.hidden = true; });
        b.addEventListener("click", function () {
          if (v.paused) { v.play(); b.textContent = "Mettre la vidéo en pause"; } else { v.pause(); b.textContent = "Relancer la vidéo"; }
        });
      }, 2500);
    });
})();
