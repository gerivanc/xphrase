/*
 * gerivan.me brand kit · Progressive Web App support (same card as dnapass.gerivan.me)
 * ---------------------------------------------------------------------------------
 * 1. Registers the project's service worker (/sw.js) so the app can be installed
 *    and keeps working offline.
 * 2. Shows the brand install card with an EN / PT-BR switch:
 *      - Chromium browsers: native prompt captured from `beforeinstallprompt`.
 *      - iOS / iPadOS: Share → Add to Home Screen.  Safari on macOS: File → Add to Dock.
 *      - Other browsers without the API (e.g. Firefox): browser menu.
 *    The card opens by itself only on pages with <body data-pwa-auto>; the ⤓ button
 *    in the top bar opens it on any page.
 * 3. Never shows when the app already runs installed and remembers "Not now" for 7 days.
 * Project texts come from <script type="application/json" id="gxPwaCfg"> (data, not code).
 */
(function () {
    'use strict';

    let CFG = { key: 'app', name: 'App', emoji: '', perks: { en: [], pt: [] } };
    try { const n = document.getElementById('gxPwaCfg'); if (n) CFG = Object.assign(CFG, JSON.parse(n.textContent)); } catch (e) { /* keep defaults */ }
    const DISMISS_KEY = CFG.key + '-install-dismissed-at';
    const SNOOZE_MS = 7 * 24 * 60 * 60 * 1000; // 7 days
    const FALLBACK_DELAY_MS = 4000;

    const N = CFG.name, E = CFG.emoji ? ' ' + CFG.emoji : '';
    const T = {
        en: {
            title: 'Install ' + N + E,
            text: 'Do you want to install ' + N + ' as an app on this device? It opens in its own window and works offline.',
            perks: CFG.perks.en,
            yes: '⤓ Install the app', ok: 'Got it', no: 'Not now', close: 'Close',
            ios: 'To install: tap the Share button, then “Add to Home Screen”.',
            macSafari: 'To install: in the Safari menu bar choose File → “Add to Dock”.',
            manual: 'To install: open your browser menu and choose “Install app” or “Add to Home screen” (if available).',
            installed: 'Installed! Look for ' + N + ' among your apps. 🎉'
        },
        pt: {
            title: 'Instalar o ' + N + E,
            text: 'Deseja instalar o ' + N + ' como aplicativo neste dispositivo? Ele abre em janela própria e funciona offline.',
            perks: CFG.perks.pt,
            yes: '⤓ Instalar o aplicativo', ok: 'Entendi', no: 'Agora não', close: 'Fechar',
            ios: 'Para instalar: toque no botão Compartilhar e depois em “Adicionar à Tela de Início”.',
            macSafari: 'Para instalar: na barra de menus do Safari escolha Arquivo → “Adicionar ao Dock”.',
            manual: 'Para instalar: abra o menu do navegador e escolha “Instalar app” ou “Adicionar à tela inicial” (se disponível).',
            installed: 'Instalado! Procure o ' + N + ' entre os seus aplicativos. 🎉'
        }
    };

    function storageGet(key) { try { return window.localStorage.getItem(key); } catch (e) { return null; } }
    function storageSet(key, value) { try { window.localStorage.setItem(key, value); } catch (e) { /* ignore */ } }

    // 1. Service worker registration (HTTPS or localhost only).
    if ('serviceWorker' in navigator && window.isSecureContext) {
        window.addEventListener('load', () => {
            navigator.serviceWorker.register('/sw.js', { scope: '/' })
                .catch((err) => console.warn(N + ': service worker registration failed:', err));
        });
    }

    const card = document.getElementById('gxPwa');
    const topBtn = document.getElementById('gxInstallBtn');
    if (!card) return;
    const el = (id) => document.getElementById(id);
    const titleEl = el('gxPwaT'), textEl = el('gxPwaP'), perksEl = el('gxPwaPerks'), howEl = el('gxPwaHow');
    const yesBtn = el('gxPwaYes'), noBtn = el('gxPwaNo'), xBtn = el('gxPwaX');
    const langBtns = Array.prototype.slice.call(card.querySelectorAll('[data-pl]'));
    const auto = document.body.hasAttribute('data-pwa-auto');

    let deferredPrompt = null; // saved `beforeinstallprompt` event
    let mode = null;           // 'prompt' | 'ios' | 'macSafari' | 'manual'
    let fallbackTimer = null;
    // The card follows the page language (EN / PT-BR pages); the EN/PT switch can still flip it.
    let lang = /^pt/i.test(document.documentElement.lang) ? 'pt' : 'en';

    function isStandalone() {
        return window.matchMedia('(display-mode: standalone)').matches ||
               window.matchMedia('(display-mode: minimal-ui)').matches ||
               window.navigator.standalone === true; // iOS Safari
    }
    function recentlyDismissed() {
        const at = Number(storageGet(DISMISS_KEY));
        return Number.isFinite(at) && at > 0 && (Date.now() - at) < SNOOZE_MS;
    }
    function rememberDismissal() { storageSet(DISMISS_KEY, String(Date.now())); }
    function isIOS() {
        const ua = navigator.userAgent || '';
        // iPadOS 13+ reports itself as "Macintosh" but has touch support.
        return /iPad|iPhone|iPod/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1);
    }
    function isMacSafari() {
        const ua = navigator.userAgent || '';
        return /Macintosh/.test(ua) && /Safari\//.test(ua) &&
               !/Chrome|Chromium|CriOS|Edg|OPR|Firefox|FxiOS/.test(ua) && navigator.maxTouchPoints <= 1;
    }
    function detectMode() { return deferredPrompt ? 'prompt' : isIOS() ? 'ios' : isMacSafari() ? 'macSafari' : 'manual'; }

    function render() {
        const t = T[lang];
        card.setAttribute('lang', lang === 'pt' ? 'pt-BR' : 'en');
        titleEl.textContent = t.title;
        textEl.textContent = t.text;
        perksEl.textContent = '';
        t.perks.forEach((p) => { const li = document.createElement('li'); li.textContent = p; perksEl.appendChild(li); });
        howEl.hidden = mode === 'prompt';
        howEl.textContent = mode && mode !== 'prompt' ? (t[mode] || t.manual) : '';
        yesBtn.textContent = mode === 'prompt' ? t.yes : t.ok;
        noBtn.textContent = t.no;
        xBtn.setAttribute('aria-label', t.close);
        langBtns.forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.pl === lang)));
    }

    function show(m, force) {
        if (isStandalone()) return;
        if (!force && recentlyDismissed()) return;
        mode = m || detectMode();
        render();
        card.hidden = false;
    }
    function hide() { card.hidden = true; mode = null; }

    langBtns.forEach((b) => b.addEventListener('click', () => { lang = b.dataset.pl; render(); }));

    // Chromium browsers support `beforeinstallprompt`; if they never fire it the
    // app is already installed or not installable, so no manual hints there.
    const hasNativePrompt = 'onbeforeinstallprompt' in window;
    // brand-prefs.js runs in <head> and may already have caught the prompt.
    function adoptEarly() {
        if (!window.__gxPrompt || deferredPrompt) return;
        deferredPrompt = window.__gxPrompt; window.__gxPrompt = null;
        if (fallbackTimer) { clearTimeout(fallbackTimer); fallbackTimer = null; }
        offerTopButton();
        if (auto) show('prompt');
    }

    // Top-bar ⤓ button: shown once installing is possible (native prompt captured,
    // or a browser where installing is a manual step), opens the card on demand.
    function offerTopButton() { if (topBtn && !isStandalone()) topBtn.hidden = false; }
    if (topBtn) topBtn.addEventListener('click', () => (card.hidden ? show(null, true) : hide()));
    if (!hasNativePrompt) offerTopButton();

    // 2a. Chromium-based browsers: capture the native install prompt.
    window.addEventListener('gx:installable', adoptEarly);
    window.addEventListener('beforeinstallprompt', (event) => {
        event.preventDefault(); // show our card instead of the mini-infobar
        window.__gxPrompt = null;
        deferredPrompt = event;
        if (fallbackTimer) { clearTimeout(fallbackTimer); fallbackTimer = null; }
        offerTopButton();
        if (auto) show('prompt');
        else if (!card.hidden) { mode = 'prompt'; render(); }
    });

    adoptEarly();

    yesBtn.addEventListener('click', async () => {
        if (mode === 'prompt' && deferredPrompt) {
            const promptEvent = deferredPrompt;
            deferredPrompt = null; // the prompt can only be used once
            hide();
            try {
                await promptEvent.prompt();
                const choice = await promptEvent.userChoice;
                if (choice && choice.outcome === 'dismissed') rememberDismissal();
            } catch (err) {
                console.warn(N + ': install prompt failed:', err);
            }
        } else {
            // Instruction-only modes: the user has read how to install.
            rememberDismissal();
            hide();
        }
    });
    noBtn.addEventListener('click', () => { rememberDismissal(); hide(); });
    xBtn.addEventListener('click', () => { rememberDismissal(); hide(); });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !card.hidden) hide(); });

    window.addEventListener('appinstalled', () => {
        deferredPrompt = null;
        hide();
        if (topBtn) topBtn.hidden = true;
        if (window.GX) window.GX.toast(T[lang].installed);
    });

    // 2b. Browsers without `beforeinstallprompt`: explain how to install manually.
    if (auto && !hasNativePrompt && !isStandalone() && !recentlyDismissed()) {
        fallbackTimer = setTimeout(() => {
            fallbackTimer = null;
            if (!deferredPrompt && card.hidden) show(detectMode());
        }, FALLBACK_DELAY_MS);
    }
})();
