/*
 * XPhrase Generation — Service Worker (PWA) · gerivan.me brand standard
 * Copyright © 2025-2026 Gerivan Costa dos Santos · MIT License
 * GitHub: https://github.com/gerivanc/xphrase
 *
 * - Makes the site installable and lets it open offline after the first visit.
 * - Only same-origin GET requests are handled; the site has no third-party
 *   requests (fonts and libraries are self-hosted).
 * - Pages: network first (fresh content), falling back to the cache offline.
 *   Static assets: cache first.
 */
'use strict';

const CACHE_VERSION = 'xphrase-brand-1';
const ASSETS = [
    "/",
    "/index-pt.html",
    "/index.html",
    "/xphrase-pt.html",
    "/xphrase.html",
    "/assets/brand/brand-prefs.js?v=1",
    "/assets/brand/brand.css?v=1",
    "/assets/brand/brand.js?v=1",
    "/assets/brand/fonts/OFL-AtkinsonHyperlegible.txt",
    "/assets/brand/fonts/OFL-JetBrainsMono.txt",
    "/assets/brand/fonts/OFL-Orbitron.txt",
    "/assets/brand/fonts/atkinson-hyperlegible-latin-400-italic.woff2",
    "/assets/brand/fonts/atkinson-hyperlegible-latin-400-normal.woff2",
    "/assets/brand/fonts/atkinson-hyperlegible-latin-700-italic.woff2",
    "/assets/brand/fonts/atkinson-hyperlegible-latin-700-normal.woff2",
    "/assets/brand/fonts/jetbrains-mono-latin-400-normal.woff2",
    "/assets/brand/fonts/jetbrains-mono-latin-700-normal.woff2",
    "/assets/brand/fonts/orbitron-latin-500-normal.woff2",
    "/assets/brand/fonts/orbitron-latin-700-normal.woff2",
    "/assets/brand/fonts/orbitron-latin-900-normal.woff2",
    "/assets/brand/icons/apple-touch-icon.png",
    "/assets/brand/icons/favicon-96x96.png",
    "/assets/brand/icons/favicon.svg",
    "/assets/brand/icons/icon-192.png",
    "/assets/brand/icons/icon-512.png",
    "/assets/brand/icons/icon-maskable-512.png",
    "/assets/brand/pwa.js?v=1",
    "/assets/css/index.css?v=1",
    "/assets/css/xphrase.css?v=1",
    "/assets/js/index-1.js?v=1",
    "/assets/js/index-pt-1.js?v=1",
    "/assets/js/xphrase-1.js?v=1",
    "/assets/js/xphrase-pt-1.js?v=1",
    "/brand/xphrase-mark-small.svg",
    "/brand/xphrase-mark-transparent.svg",
    "/brand/xphrase-mark.svg",
    "/favicon.svg",
    "/site.webmanifest",
    "/xphrase-data.js",
    "/xphrase-engine.js"
];

self.addEventListener('install', (event) => {
    event.waitUntil(caches.open(CACHE_VERSION).then((cache) =>
        Promise.all(ASSETS.map((url) => cache.add(url).catch(() => undefined)))
    ).then(() => self.skipWaiting()));
});

self.addEventListener('activate', (event) => {
    event.waitUntil(caches.keys().then((keys) =>
        Promise.all(keys.filter((k) => k !== CACHE_VERSION).map((k) => caches.delete(k)))
    ).then(() => self.clients.claim()));
});

self.addEventListener('fetch', (event) => {
    const req = event.request;
    if (req.method !== 'GET') return;
    const url = new URL(req.url);
    if (url.origin !== self.location.origin) return;
    if (req.mode === 'navigate') {
        event.respondWith(fetch(req).then((res) => {
            const copy = res.clone();
            caches.open(CACHE_VERSION).then((c) => c.put(req, copy));
            return res;
        }).catch(async () => (await caches.match(req)) || (await caches.match('/xphrase.html')) || caches.match('/')));
        return;
    }
    event.respondWith(caches.match(req).then((hit) => hit || fetch(req).then((res) => {
        if (res.ok) { const copy = res.clone(); caches.open(CACHE_VERSION).then((c) => c.put(req, copy)); }
        return res;
    })));
});
