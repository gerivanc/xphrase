/* gerivan.me brand kit · display preferences — runs in <head> before first paint.
   Text size and animations are stored only in this browser (localStorage) and
   default to the operating-system setting. Same behaviour as dnapass.gerivan.me. */
(function () {
  var d = document.documentElement, g = function (k) { try { return localStorage.getItem('gx-' + k); } catch (e) { return null; } };
  var reduce = !!(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
  var fs = g('fs'); if (fs !== '1' && fs !== '2' && fs !== '3') fs = '1';
  var motion = g('motion'); if (motion !== 'on' && motion !== 'off') motion = reduce ? 'off' : 'on';
  d.setAttribute('data-gx-fs', fs); d.setAttribute('data-gx-motion', motion);
})();

/* Catch the install prompt as early as possible (Chromium can fire it before the
   deferred pwa.js runs); pwa.js adopts it from window.__gxPrompt. */
window.__gxPrompt = null;
window.addEventListener('beforeinstallprompt', function (e) {
  e.preventDefault(); window.__gxPrompt = e;
  window.dispatchEvent(new Event('gx:installable'));
});

/* Embedded as a live demo inside another page of the same project: hide the chrome. */
try { if (window.top !== window.self) document.documentElement.setAttribute('data-gx-framed', ''); } catch (e) { document.documentElement.setAttribute('data-gx-framed', ''); }
