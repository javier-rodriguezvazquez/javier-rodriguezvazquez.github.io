/* javierrodriguezvazquez.es — progressive enhancement only.
   Every page is complete without this file. */
(function () {
  'use strict';
  var root = document.documentElement;
  root.classList.add('js');

  var store = {
    set: function (k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  };

  /* ---- theme toggle (dark is the default) ---- */
  var themeBtn = document.querySelector('[data-theme-toggle]');
  function paintThemeBtn() {
    if (!themeBtn) return;
    var light = root.getAttribute('data-theme') === 'light';
    themeBtn.textContent = light ? 'Dark' : 'Light';
    themeBtn.setAttribute('aria-label', light ? 'Switch to dark theme' : 'Switch to light theme');
  }
  if (themeBtn) {
    themeBtn.hidden = false;
    paintThemeBtn();
    themeBtn.addEventListener('click', function () {
      var light = root.getAttribute('data-theme') === 'light';
      if (light) { root.removeAttribute('data-theme'); store.set('theme', 'dark'); }
      else { root.setAttribute('data-theme', 'light'); store.set('theme', 'light'); }
      paintThemeBtn();
    });
  }

  /* ---- mobile menu ---- */
  var menuBtn = document.querySelector('.menu-btn');
  var nav = document.getElementById('site-nav');
  if (menuBtn && nav) {
    var setOpen = function (open) {
      menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
      nav.classList.toggle('is-open', open);
    };
    menuBtn.addEventListener('click', function () {
      setOpen(menuBtn.getAttribute('aria-expanded') !== 'true');
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && menuBtn.getAttribute('aria-expanded') === 'true') { setOpen(false); menuBtn.focus(); }
    });
    nav.addEventListener('click', function (e) { if (e.target.closest('a')) setOpen(false); });
  }

  /* ---- hero figure: highlight the remembered cue ---- */
  var fig = document.querySelector('.hero-fig');
  if (fig) {
    var controls = fig.querySelector('.fig-controls');
    var hl = fig.querySelector('.hl-btn');
    if (controls) controls.hidden = false;
    if (hl) hl.addEventListener('click', function () {
      var on = hl.getAttribute('aria-pressed') !== 'true';
      hl.setAttribute('aria-pressed', on ? 'true' : 'false');
      fig.classList.toggle('is-highlighted', on);
    });
  }

  /* ---- publication catalogue filters ---- */
  var form = document.getElementById('pub-filters');
  if (form) {
    var q = document.getElementById('pub-q');
    var year = document.getElementById('pub-year');
    var pills = form.querySelectorAll('.type-pill');
    var pubs = document.querySelectorAll('.pub');
    var groups = document.querySelectorAll('.year-group');
    var empty = document.getElementById('pub-empty');
    var count = document.getElementById('pub-count');
    var total = pubs.length;
    var type = 'all';
    var norm = function (s) {
      return s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').trim();
    };
    var apply = function () {
      var nq = norm(q.value);
      var terms = nq ? nq.split(/\s+/) : [];
      var y = year.value;
      var shown = 0;
      pubs.forEach(function (li) {
        var ok = (y === 'all' || li.dataset.year === y) &&
                 (type === 'all' || li.dataset.type === type) &&
                 terms.every(function (term) { return li.dataset.search.indexOf(term) !== -1; });
        li.hidden = !ok;
        if (ok) shown++;
      });
      groups.forEach(function (g) { g.hidden = !g.querySelector('.pub:not([hidden])'); });
      empty.hidden = shown !== 0;
      count.textContent = shown === total ? total + ' publications' : shown + ' of ' + total + ' publications';
      var params = new URLSearchParams();
      if (q.value.trim()) params.set('q', q.value.trim());
      if (y !== 'all') params.set('year', y);
      if (type !== 'all') params.set('type', type);
      var qs = params.toString();
      history.replaceState(null, '', location.pathname + (qs ? '?' + qs : ''));
    };
    var setType = function (t) {
      type = t;
      pills.forEach(function (p) { p.setAttribute('aria-pressed', p.dataset.type === t ? 'true' : 'false'); });
    };
    var reset = function () { q.value = ''; year.value = 'all'; setType('all'); apply(); q.focus(); };

    var params = new URLSearchParams(location.search);
    if (params.get('q')) q.value = params.get('q');
    var requestedYear = params.get('year');
    var requestedType = params.get('type');
    if (Array.from(year.options).some(function (option) { return option.value === requestedYear; })) year.value = requestedYear;
    setType(Array.from(pills).some(function (pill) { return pill.dataset.type === requestedType; }) ? requestedType : 'all');

    form.hidden = false;
    form.addEventListener('submit', function (e) { e.preventDefault(); });
    q.addEventListener('input', apply);
    year.addEventListener('change', apply);
    pills.forEach(function (p) { p.addEventListener('click', function () { setType(p.dataset.type); apply(); }); });
    document.getElementById('pub-reset').addEventListener('click', reset);
    apply();
  }

  /* ---- copy BibTeX ---- */
  document.querySelectorAll('[data-copy]').forEach(function (btn) {
    btn.hidden = false;
    btn.addEventListener('click', function () {
      var el = document.getElementById(btn.dataset.copy);
      if (!el || !navigator.clipboard) return;
      navigator.clipboard.writeText(el.textContent).then(function () {
        var t = btn.textContent; btn.textContent = 'Copied'; setTimeout(function () { btn.textContent = t; }, 1500);
      });
    });
  });
})();
