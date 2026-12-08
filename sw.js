// Offline support. The app shell is cached on install. Lesson files and audio
// are cached the first time they load, so they keep working without internet.
const VERSION = 'v9';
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
  if (url.pathname.endsWith('.mp3')) {
    // Audio never changes once made: cache first.
    e.respondWith(caches.open('content').then(async (c) => (await c.match(e.request)) || fetch(e.request).then((r) => { if (r.ok) c.put(e.request, r.clone()); return r; })));
    return;
  }
  // Everything else (app code and lessons): always ask the network first, skipping the
  // browser's own cache, so updates show on the next open. Use the saved copy when offline.
  const cacheName = isContent ? 'content' : `shell-${VERSION}`;
  e.respondWith((async () => {
    const c = await caches.open(cacheName);
    try {
      const r = await Promise.race([
        fetch(e.request, { cache: 'no-cache' }),
        new Promise((_, no) => setTimeout(() => no(new Error('slow')), 4000)),
      ]);
      if (r.ok) c.put(e.request, r.clone());
      return r;
    } catch {
      return (await c.match(e.request)) || (await caches.match(e.request)) || caches.match('index.html');
    }
  })());
});
