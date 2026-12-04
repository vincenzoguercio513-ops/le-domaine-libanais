/* Le Domaine Libanais : interactions légères, sans dépendance */
(function () {
  'use strict';
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Année du pied de page */
  document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });

  /* En-tête : bordure au défilement */
  var header = document.querySelector('.site-header');
  var onScroll = function () { if (header) header.classList.toggle('is-scrolled', window.scrollY > 8); };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* Menu mobile */
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('menu-principal');
  function closeNav() {
    if (!toggle) return;
    toggle.setAttribute('aria-expanded', 'false');
    toggle.setAttribute('aria-label', 'Ouvrir le menu');
    nav.classList.remove('is-open');
    document.body.style.overflow = '';
  }
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      if (toggle.getAttribute('aria-expanded') === 'true') { closeNav(); return; }
      toggle.setAttribute('aria-expanded', 'true');
      toggle.setAttribute('aria-label', 'Fermer le menu');
      nav.classList.add('is-open');
      document.body.style.overflow = 'hidden';
      var first = nav.querySelector('a');
      if (first) first.focus();
    });
    nav.addEventListener('click', function (e) { if (e.target.closest('a')) closeNav(); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') { closeNav(); toggle.focus(); }
    });
    var mq = window.matchMedia('(min-width: 901px)');
    if (mq.addEventListener) mq.addEventListener('change', function (m) { if (m.matches) closeNav(); });
  }

  /* Apparition au défilement */
  var reveals = document.querySelectorAll('.reveal');
  if (!reduceMotion && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('is-visible'); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    reveals.forEach(function (el, i) { el.style.transitionDelay = (i % 3) * 70 + 'ms'; io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add('is-visible'); });
  }

  /* Ouvert / fermé (heure de Paris) */
  function parisNow() {
    var parts = new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Paris', weekday: 'short', hour: '2-digit', minute: '2-digit', hour12: false }).formatToParts(new Date());
    var get = function (t) { var p = parts.find(function (x) { return x.type === t; }); return p ? p.value : ''; };
    var days = { Sun: 0, Mon: 1, Tue: 2, Wed: 3, Thu: 4, Fri: 5, Sat: 6 };
    return { day: days[get('weekday')], minutes: (parseInt(get('hour'), 10) % 24) * 60 + parseInt(get('minute'), 10) };
  }
  var slots = [[11 * 60, 14 * 60], [18 * 60, 22 * 60]];
  var now = parisNow();
  var fmt = function (m) { return Math.floor(m / 60) + 'h' + (m % 60 ? String(m % 60).padStart(2, '0') : ''); };
  document.querySelectorAll('[data-open-status]').forEach(function (status) {
    var openDay = now.day !== 0;
    var current = openDay && slots.find(function (s) { return now.minutes >= s[0] && now.minutes < s[1]; });
    if (current) {
      status.textContent = 'Ouvert maintenant · jusqu’à ' + fmt(current[1]);
    } else {
      var next = openDay && slots.find(function (s) { return now.minutes < s[0]; });
      status.classList.add('is-closed');
      if (next) status.textContent = 'Fermé · ouvre à ' + fmt(next[0]);
      else status.textContent = (now.day === 6 || now.day === 0) ? 'Fermé · ouvre lundi à 11h' : 'Fermé · ouvre demain à 11h';
    }
  });
  var row = document.querySelector('[data-hours] tr[data-day="' + now.day + '"]');
  if (row) {
    row.classList.add('is-today');
    row.querySelector('th').insertAdjacentHTML('beforeend', ' <span class="visually-hidden">(aujourd’hui)</span>');
  }

  /* ---- Plan : chargé uniquement après accord explicite du visiteur ----
     Aucun contenu tiers n'est chargé avant le clic ; l'accord vaut pour
     cette page seulement et n'est pas mémorisé. */
  document.querySelectorAll('[data-map]').forEach(function (box) {
    var btn = box.querySelector('[data-map-accept]');
    if (!btn) return;
    btn.addEventListener('click', function () {
      var frame = document.createElement('iframe');
      frame.title = 'Plan d’accès au Domaine Libanais, Santeny';
      frame.src = box.getAttribute('data-src');
      frame.referrerPolicy = 'no-referrer';
      box.innerHTML = '';
      box.appendChild(frame);
      frame.focus();
    });
  });

  /* ---- Page carte : rubrique active ---- */
  var catLinks = Array.prototype.slice.call(document.querySelectorAll('.cat-nav a'));
  if (catLinks.length && 'IntersectionObserver' in window) {
    var map = {};
    catLinks.forEach(function (a) { map[a.getAttribute('href').slice(1)] = a; });
    var setActive = function (id) {
      var a = map[id];
      if (!a) return;
      catLinks.forEach(function (l) { l.classList.remove('is-active'); l.removeAttribute('aria-current'); });
      a.classList.add('is-active');
      a.setAttribute('aria-current', 'true');
      var navEl = a.closest('.cat-nav');
      navEl.scrollTo({ left: a.offsetLeft - navEl.clientWidth / 2 + a.clientWidth / 2, behavior: reduceMotion ? 'auto' : 'smooth' });
    };
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) setActive(en.target.id); });
    }, { rootMargin: '-40% 0px -55% 0px' });
    document.querySelectorAll('.menu-section').forEach(function (s) { spy.observe(s); });
  }

  /* ---- Page carte : filtre végétarien ---- */
  var vegBtn = document.querySelector('[data-veg-toggle]');
  if (vegBtn) {
    vegBtn.addEventListener('click', function () {
      var on = vegBtn.getAttribute('aria-pressed') !== 'true';
      vegBtn.setAttribute('aria-pressed', String(on));
      document.body.classList.toggle('veg-only', on);
      catLinks.forEach(function (a) {
        var sec = document.getElementById(a.getAttribute('href').slice(1));
        a.parentElement.hidden = on && !!sec && sec.classList.contains('no-veg');
      });
    });
  }
})();
