// Offline-Unterstützung: erst das Netz fragen (damit Updates sofort ankommen),
// ohne oder bei sehr langsamem Netz die zuletzt gespeicherte Version nutzen.
const CACHE = 'trainingpro-v83';
const FILES = ['./app.html', './drei.js', './manifest.webmanifest', './apple-touch-icon.png', './icon-512.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES.map(f => new Request(f, { cache: 'reload' })))).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== location.origin) return;
  // Die Datenbank immer frisch vom Netz, nie aus dem Zwischenspeicher.
  if (new URL(req.url).pathname.startsWith('/_data/')) return;
  const p = new URL(req.url).pathname;
  const cached = () => caches.match(req, { ignoreSearch: true });
  // Bilder ändern sich praktisch nie: sofort aus dem Speicher, sonst laden und merken (jede neue Version lädt sie frisch).
  if (/\/img\/.+\.(jpg|jpeg|png|webp|svg)$/.test(p)) {
    e.respondWith(caches.open(CACHE).then(c => c.match(req).then(hit => hit || fetch(req).then(res => { if (res.ok) c.put(req, res.clone()); return res; }))));
    return;
  }
  // Netz zuerst. Eine Fehlerseite (z. B. 404, wenn die alte Adresse abgeschaltet ist) ersetzt nie die gespeicherte App.
  // App und 3D-Datei immer frisch prüfen, nicht aus dem Browser-Zwischenspeicher.
  const frisch = /\/(app\.html|drei\.js)$/.test(p) ? fetch(req, { cache: 'no-cache' }).catch(() => fetch(req)) : fetch(req);
  const net = frisch.then(res => {
    if (!res.ok) return cached().then(r => r || (req.mode === 'navigate' ? caches.match('./app.html') : null)).then(r => r || res);
    if (res.status === 200) { const copy = res.clone(); e.waitUntil(caches.open(CACHE).then(c => c.put(req, copy)).catch(() => {})); }
    return res;
  });
  // Schlechtes Netz (z. B. im Gym-Keller): nach 2 Sekunden mit der gespeicherten Version starten, das Update lädt im Hintergrund weiter.
  const slow = new Promise(r => setTimeout(r, 2000)).then(cached).then(r => r || net);
  e.waitUntil(net.catch(() => {}));
  e.respondWith(Promise.race([net, slow]).catch(() => cached().then(r => r || (req.mode === 'navigate' ? caches.match('./app.html') : Response.error()))));
});
