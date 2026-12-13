// cheetah vinyl – appli installable.
// Pages : toujours la version en ligne d'abord (jamais de page périmée), copie gardée pour le hors connexion.
// Images du site : servies depuis le cache quand elles y sont déjà.
const V = 'cv-1';
const OFFLINE = '/offline.html';
self.addEventListener('install', e => {
  e.waitUntil(caches.open(V).then(c => c.addAll([OFFLINE, '/', '/img-logo.png'])).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== V).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const r = e.request;
  if (r.method !== 'GET') return;
  const u = new URL(r.url);
  if (u.origin !== location.origin) return; // Systeme.io, Google, TikTok… jamais interceptés
  if (r.mode === 'navigate') {
    e.respondWith(fetch(r).then(res => {
      if (res.ok) { const c = res.clone(); caches.open(V).then(k => k.put(r, c)); }
      return res;
    }).catch(() => caches.match(r, {ignoreSearch: true}).then(m => m || caches.match(OFFLINE))));
    return;
  }
  if (/\.(jpg|jpeg|png|webp)$/i.test(u.pathname)) {
    e.respondWith(caches.match(r).then(m => m || fetch(r).then(res => {
      if (res.ok) { const c = res.clone(); caches.open(V).then(k => k.put(r, c)); }
      return res;
    })));
  }
});
