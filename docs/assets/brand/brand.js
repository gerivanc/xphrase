/* ==========================================================================
   gerivan.me brand kit · shared chrome (same interactions as dnapass.gerivan.me)
   Top bar fit, mobile menu, display options, progress bar, back-to-top,
   toast, keyboard shortcuts — plus the CSP-safe replacements for the old
   inline handlers (data-gx-open / data-gx-href / data-gx-onerror / data-gx-block).
   Vanilla JS, no dependencies, no trackers.
   ========================================================================== */
(function () {
  'use strict';
  var D = document, R = D.documentElement;
  function $(s, r) { return (r || D).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || D).querySelectorAll(s)); }
  function store(k, v) { try { if (v === undefined) return localStorage.getItem('gx-' + k); localStorage.setItem('gx-' + k, v); } catch (e) { return null; } }
  var PT = /^pt/i.test(R.lang);

  var yr = $('#gxYear'); if (yr) yr.textContent = String(new Date().getFullYear());

  /* ---------------------------------------------------------------- CSP-safe actions (were inline on* attributes) */
  D.addEventListener('click', function (e) {
    var t = e.target.closest ? e.target.closest('[data-gx-open],[data-gx-href]') : null;
    if (!t) return;
    var u = t.getAttribute('data-gx-open');
    if (u) { window.open(u, '_blank', 'noopener,noreferrer'); return; }
    u = t.getAttribute('data-gx-href'); if (u) location.href = u;
  });
  $$('[data-gx-block]').forEach(function (el) {
    el.getAttribute('data-gx-block').split(/\s+/).forEach(function (ev) { if (ev) el.addEventListener(ev, function (e) { e.preventDefault(); }); });
  });
  $$('[data-gx-onerror]').forEach(function (el) {
    var fn = el.getAttribute('data-gx-onerror');
    el.addEventListener('error', function () { if (typeof window[fn] === 'function') window[fn](el); });
  });

  /* ---------------------------------------------------------------- top bar fit */
  var tbIn = $('.gx-tb-in');
  function fitTopbar() {
    if (!tbIn) return;
    tbIn.classList.remove('tb-compact', 'tb-nonav');
    ['tb-compact', 'tb-nonav'].some(function (c) {
      if (tbIn.scrollWidth <= tbIn.clientWidth + 1) return true;
      tbIn.classList.add(c); return false;
    });
    var m = $('#gxMnav'); if (m) m.classList.toggle('desk-off', !tbIn.classList.contains('tb-nonav'));
  }
  fitTopbar();
  addEventListener('resize', fitTopbar);
  addEventListener('load', fitTopbar);
  if (D.fonts && D.fonts.ready) D.fonts.ready.then(fitTopbar);

  /* ---------------------------------------------------------------- toast */
  var toastT;
  function toast(msg) {
    var t = $('#gxToast'); if (!t) return;
    t.textContent = msg; t.classList.add('show');
    clearTimeout(toastT); toastT = setTimeout(function () { t.classList.remove('show'); }, 1800);
  }
  window.GX = { toast: toast, pt: PT };

  /* ---------------------------------------------------------------- display preferences */
  var panel = $('#gxA11y'), a11yBtn = $('#gxA11yBtn');
  function syncSeg() {
    $$('.gx-seg').forEach(function (s) {
      var cur = R.getAttribute('data-gx-' + s.getAttribute('data-pref'));
      $$('button', s).forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-v') === cur)); });
    });
  }
  function setPref(k, v) { R.setAttribute('data-gx-' + k, v); store(k, v); syncSeg(); if (k === 'fs') fitTopbar(); }
  $$('.gx-seg button').forEach(function (b) {
    b.addEventListener('click', function () { setPref(b.parentNode.getAttribute('data-pref'), b.getAttribute('data-v')); });
  });
  function togglePanel(open) {
    if (!panel || !a11yBtn) return;
    open = open === undefined ? panel.hidden : open;
    panel.hidden = !open; a11yBtn.setAttribute('aria-expanded', String(open));
    if (open) { toggleMenu(false); var f = $('button[aria-pressed="true"]', panel) || $('button', panel); if (f) f.focus(); }
  }
  if (a11yBtn) a11yBtn.addEventListener('click', function () { togglePanel(); });
  var a11yX = $('#gxA11yX'); if (a11yX) a11yX.addEventListener('click', function () { togglePanel(false); a11yBtn.focus(); });
  syncSeg();

  /* ---------------------------------------------------------------- mobile menu */
  var menuBtn = $('#gxMenuBtn'), mnav = $('#gxMnav');
  function toggleMenu(open) {
    if (!menuBtn || !mnav) return;
    open = open === undefined ? mnav.hidden : open;
    mnav.hidden = !open; menuBtn.setAttribute('aria-expanded', String(open));
  }
  if (menuBtn) menuBtn.addEventListener('click', function () { toggleMenu(); if (!mnav.hidden) togglePanel(false); });
  if (mnav) $$('a', mnav).forEach(function (a) { a.addEventListener('click', function () { toggleMenu(false); }); });

  D.addEventListener('click', function (e) {
    if (panel && !panel.hidden && !panel.contains(e.target) && !a11yBtn.contains(e.target)) togglePanel(false);
    if (mnav && !mnav.hidden && !mnav.contains(e.target) && !menuBtn.contains(e.target)) toggleMenu(false);
  });
  D.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') {
      if (panel && !panel.hidden) { togglePanel(false); a11yBtn.focus(); return; }
      if (mnav && !mnav.hidden) { toggleMenu(false); menuBtn.focus(); return; }
    }
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    var t = e.target; if (/INPUT|TEXTAREA|SELECT|BUTTON/.test(t.tagName) || t.isContentEditable) return;
    var k = (e.key || '').toLowerCase();
    if (k === 'a') togglePanel();
    else if (k === 'l') { var l = $('.gx-lang'); if (l) location.href = l.href; }
  });

  /* ---------------------------------------------------------------- scroll: progress + back to top */
  var prog = $('#gxProg'), totop = $('.gx-totop'), ticking = false;
  function onScroll() {
    if (ticking) return; ticking = true;
    requestAnimationFrame(function () {
      var y = scrollY, vh = innerHeight, H = R.scrollHeight - vh;
      if (prog) prog.style.width = (H > 0 ? Math.min(100, y / H * 100) : 0) + '%';
      if (totop) totop.classList.toggle('show', y > vh * .9);
      ticking = false;
    });
  }
  addEventListener('scroll', onScroll, { passive: true }); onScroll();
})();
