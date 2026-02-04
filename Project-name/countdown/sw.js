const CACHE_NAME = 'countdown-v9';
const ASSETS_TO_CACHE = [
    './index.html',
    './manifest.json',
    './icons/app-icon.png',
    './assets/tailwind.js?v=3',
    './assets/vue.js?v=9',
    './assets/dayjs-full.js?v=9',
    './assets/lunar.js?v=9',
    './assets/html2canvas.js?v=9'
];

self.addEventListener('install', (event) => {
    // 强制跳过等待，立即接管
    self.skipWaiting();
    event.waitUntil(
        caches.open(CACHE_NAME).then(async (cache) => {
            await cache.addAll(ASSETS_TO_CACHE);
        })
    );
});

self.addEventListener('activate', (event) => {
    // 立即控制所有页面
    event.waitUntil(clients.claim());
    event.waitUntil(
        caches.keys().then((cacheNames) => {
            return Promise.all(
                cacheNames.map((cacheName) => {
                    if (cacheName !== CACHE_NAME) {
                        console.log('Deleting old cache:', cacheName);
                        return caches.delete(cacheName);
                    }
                })
            );
        })
    );
});

self.addEventListener('fetch', (event) => {
    event.respondWith(
        caches.match(event.request)
            .then((response) => response || fetch(event.request))
    );
});
