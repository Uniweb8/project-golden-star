// Project Golden Star — Shared PWA Install + Dual Print (Designed vs Simple B&W) Helper
(function () {
  let deferredPrompt = null;

  // Register root Service Worker
  if ('serviceWorker' in navigator && (location.protocol === 'https:' || location.hostname === 'localhost')) {
    navigator.serviceWorker.register('../../sw.js').catch(() => {});
  }

  window.addEventListener('beforeinstallprompt', (e) => {
    e.preventDefault();
    deferredPrompt = e;
    const btn = document.getElementById('pwa-install-btn');
    if (btn) btn.style.display = 'inline-flex';
  });

  window.installGoldenStarApp = async function (appName) {
    if (deferredPrompt) {
      deferredPrompt.prompt();
      await deferredPrompt.userChoice;
      deferredPrompt = null;
    } else {
      alert(
        'Install ' + (appName || 'Web App') + ':\n\n' +
        '• Android / Chrome / Edge: Open browser menu (⋮) → Tap "Install app" or "Add to Home screen".\n' +
        '• iPhone / iPad (Safari): Tap Share (↑) → Tap "Add to Home Screen".'
      );
    }
  };

  window.printDesignedPDF = function () {
    document.body.classList.remove('print-bw');
    window.print();
  };

  window.printSimpleBWPDF = function () {
    document.body.classList.add('print-bw');
    setTimeout(() => {
      window.print();
      setTimeout(() => document.body.classList.remove('print-bw'), 600);
    }, 60);
  };
})();
