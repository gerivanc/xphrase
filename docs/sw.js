/*
 * XPhrase Generation - Service Worker (PWA)
 * Copyright © 2025-2026 Gerivan Costa dos Santos
 * GitHub: https://github.com/gerivanc/xphrase
 * MIT License: https://github.com/gerivanc/xphrase/blob/main/LICENSE
 * Version: 2.0.0
 *
 * Purpose:
 *   - Makes xphrase.html installable as a Progressive Web App on desktop and
 *     mobile. It is registered ONLY by xphrase.html, with scope "./xphrase",
 *     so the Interactive README (index.html) is never controlled by it.
 *   - Lets the installed app open and generate phrases fully offline: the
 *     grammar engine (xphrase-engine.js) and lexicons (xphrase-data.js) run
 *     100% in the browser, so once cached nothing ever needs the network.
 *
 * Privacy / freshness notes:
 *   - Generated phrases never leave the device; this worker only caches the
 *     static application shell, icons and the two web fonts.
 *   - Page navigations are network-first, so an online visitor always gets the
 *     latest release; the cache is only a fallback.
 */

'use strict';

// Bump on every release so old caches are discarded.
const CACHE_VERSION = 'xphrase-v2.0.0';
const FONT_CACHE = 'xphrase-fonts-v1';

// Application shell. Required entries must exist or installation fails.
const REQUIRED_ASSETS = [
    './xphrase.html',
    './xphrase-engine.js',
    './xphrase-data.js',
    './site.webmanifest'
];

// Nice-to-have assets: a missing file must NOT break installation.
const OPTIONAL_ASSETS = [
    './favicon.svg',
    './favicon.ico',
    './favicon-96x96.png',
    './apple-touch-icon.png',
    './icon-192.png',
    './icon-512.png',
    './icon-maskable-192.png',
    './icon-maskable-512.png',
    './brand/xphrase-mark-transparent.svg'
];

const FONT_HOSTS = ['fonts.googleapis.com', 'fonts.gstatic.com'];

self.addEventListener('install', (event) => {
    event.waitUntil((async () => {
        const cache = await caches.open(CACHE_VERSION);
        await cache.addAll(REQUIRED_ASSETS);
        await Promise.all(OPTIONAL_ASSETS.map((url) => cache.add(url).catch(() => undefined)));
        await self.skipWaiting();
    })());
});

self.addEventListener('activate', (event) => {
    event.waitUntil((async () => {
        const keys = await caches.keys();
        await Promise.all(keys
            .filter((key) => key.startsWith('xphrase-') && key !== CACHE_VERSION && key !== FONT_CACHE)
            .map((key) => caches.delete(key)));
        await self.clients.claim();
    })());
});

// Network first, cached shell as fallback (ignores ?lang=... shortcut params).
async function handleNavigation(request) {
    const cache = await caches.open(CACHE_VERSION);
    try {
        const response = await fetch(request);
        if (response && response.ok) {
            cache.put('./xphrase.html', response.clone());
        }
        return response;
    } catch (err) {
        return (await cache.match(request, { ignoreSearch: true })) ||
               (await cache.match('./xphrase.html')) ||
               new Response('<h1>XPhrase is offline</h1>', { headers: { 'Content-Type': 'text/html' } });
    }
}

// Stale-while-revalidate for same-origin static files.
async function handleAsset(request, event) {
    const cache = await caches.open(CACHE_VERSION);
    const cached = await cache.match(request, { ignoreSearch: true });
    const network = fetch(request).then((response) => {
        if (response && response.ok && !new URL(request.url).search) {
            cache.put(request, response.clone());
        }
        return response;
    }).catch(() => undefined);
    if (cached) {
        event.waitUntil(network);
        return cached;
    }
    return (await network) || new Response('', { status: 504, statusText: 'Offline' });
}

// Cache-first for Google Fonts, so the installed app keeps its look offline.
async function handleFont(request) {
    const cache = await caches.open(FONT_CACHE);
    const cached = await cache.match(request);
    if (cached) return cached;
    try {
        const response = await fetch(request);
        if (response && (response.ok || response.type === 'opaque')) {
            cache.put(request, response.clone());
        }
        return response;
    } catch (err) {
        return new Response('', { status: 504, statusText: 'Offline' });
    }
}

self.addEventListener('fetch', (event) => {
    const request = event.request;
    if (request.method !== 'GET') return;
    const url = new URL(request.url);

    if (FONT_HOSTS.includes(url.hostname)) {
        event.respondWith(handleFont(request));
        return;
    }
    if (url.origin !== self.location.origin) return; // everything else: browser default

    if (request.mode === 'navigate') {
        event.respondWith(handleNavigation(request));
        return;
    }
    event.respondWith(handleAsset(request, event));
});
