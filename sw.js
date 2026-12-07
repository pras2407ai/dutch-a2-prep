// Offline support. The app shell is cached on install. Lesson files and audio
// are cached the first time they load, so they keep working without internet.
const VERSION = 'v6';
const SHELL = [
  './', 'index.html', 'styles.css', 'manifest.webmanifest',
  'js/app.js', 'js/course.js', 'js/store.js', 'js/sync.js', 'js/audio.js', 'js/speech.js', 'js/config.js', 'js/plan.js',
  'icons/icon-192.png', 'icons/icon-512.png', 'icons/apple-touch-icon.png',
];

self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(`shell-${VERSION}`).then((c) => c.addAll(SHELL)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', (e) => {
  e.waitUntil(caches.keys().then((keys) => Promise.all(keys.filter((k) => k.startsWith('shell-') && k !== `shell-${VERSION}`).map((k) => caches.delete(k))))
    .then(() => self.clients.claim()));
});

self.addEventListener('fetch', (e) => {
  const url = new URL(e.request.url);
  if (e.request.method !== 'GET' || url.origin !== location.origin) return; // board data always goes to the network
  const isContent = url.pathname.includes('/content/') || url.pathname.includes('/audio/');
  if (isContent) {
    // Lessons and audio: serve from cache, refresh in the background.
    e.respondWith(caches.open('content').then(async (c) => {
      const hit = await c.match(e.request);
      const net = fetch(e.request).then((r) => { if (r.ok) c.put(e.request, r.clone()); return r; }).catch(() => hit);
      return hit || net;
    }));
    return;
  }
  // App shell: network first so updates arrive, cache when offline.
  e.respondWith(fetch(e.request).then((r) => {
    if (r.ok) caches.open(`shell-${VERSION}`).then((c) => c.put(e.request, r.clone()));
    return r;
  }).catch(() => caches.match(e.request).then((m) => m || caches.match('index.html'))));
});
