// Project Golden Star — PWA Service Worker (Offline Shell + Fast Cache)
const CACHE_NAME = 'golden-star-v2';
const CORE_ASSETS = [
  './index.html',
  './portals/golden-star-hub/index.html',
  './portals/progress-report-portal/index.html',
  './portals/administrative-portal/index.html',
  './portals/review-portal/index.html',
  './portals/shared/pwa-helper.js',
  './data/firebase-config.js',
  './data/golden_star_state.json'
];

self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(CACHE_NAME).then((c) => c.addAll(CORE_ASSETS).catch(() => {})));
  self.skipWaiting();
});

self.addEventListener('activate', (e) => {
  e.waitUntil(
    caches.keys().then((keys) => Promise.all(keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k))))
  );
  self.clients.claim();
});

self.addEventListener('fetch', (e) => {
  if (e.request.method !== 'GET') return;
  e.respondWith(
    fetch(e.request)
      .then((res) => {
        const clone = res.clone();
        caches.open(CACHE_NAME).then((c) => c.put(e.request, clone)).catch(() => {});
        return res;
      })
      .catch(() => caches.match(e.request))
  );
});
