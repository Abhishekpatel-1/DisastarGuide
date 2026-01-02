const CACHE_NAME = "disaster-cache-v2";

self.addEventListener("install", event => {
  event.waitUntil(
    caches.open(CACHE_NAME).then(cache => {
      return cache.addAll([
        "./",
        "./index.html",
        "./style.css",
        "./survival.html"
      ]);
    })
  );
});

self.addEventListener("fetch", event => {

  // ❌ DO NOT CACHE BACKEND REQUESTS
  if (event.request.url.includes("127.0.0.1:5000")) {
    return;
  }

  event.respondWith(
    caches.match(event.request).then(response => {
      return response || fetch(event.request);
    })
  );
});
