// Newest version when online, last saved version when offline or if the website is taken down.
const CACHE = 'training-log-4';
const FILES = ['./', 'manifest.webmanifest', 'three.module.min.js', 'body.js', 'fonts/sofia-sans.woff2', 'fonts/sofia-sans-extra-condensed.woff2', 'icon-180.png', 'icon-192.png', 'icon-512.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())));

self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(
    fetch(e.request)
      .then(r => {
        if (r.ok) {
          const copy = r.clone();
          e.waitUntil(caches.open(CACHE).then(c => c.put(e.request, copy)));
        }
        return r.ok ? r : caches.match(e.request, { ignoreSearch: true }).then(c => c || r);
      })
      .catch(() => caches.match(e.request, { ignoreSearch: true }))
  );
});
