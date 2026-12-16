/**
 * PiggyMath 3D - Centralized Multi-Network Ad Configuration
 * Supports Google AdSense, Monetag, and Adsterra with duplicate-script prevention.
 */
(function () {
  if (window.PiggyMathAdsLoaded) return;
  window.PiggyMathAdsLoaded = true;

  window.PiggyMathAds = {
    adsense: {
      enabled: true,
      publisherId: "ca-pub-5852133666151494",
      autoAds: true,
      status: "configured"
    },
    monetag: {
      enabled: true,
      zoneId: "12505190",
      status: "configured"
    },
    adsterra: {
      enabled: false,
      scriptUrl: "https://asiafilm.org/4/1f611a02f053cf8272f9cb6d0a440db4",
      status: "disabled_for_adsense_safety"
    }
  };

  function loadAdSense() {
    const cfg = window.PiggyMathAds.adsense;
    if (!cfg.enabled || !cfg.publisherId) return;
    if (document.querySelector('script[src*="pagead2.googlesyndication.com"]')) return;
    const s = document.createElement("script");
    s.async = true;
    s.crossOrigin = "anonymous";
    s.src = "https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=" + encodeURIComponent(cfg.publisherId);
    s.onerror = function () { /* Fail silently without breaking game */ };
    document.head.appendChild(s);
  }

  function loadAdsterra() {
    const cfg = window.PiggyMathAds.adsterra;
    if (!cfg.enabled || !cfg.scriptUrl) return;
    if (document.querySelector('script[data-network="adsterra"]')) return;
    const s = document.createElement("script");
    s.async = true;
    s.dataset.network = "adsterra";
    s.src = cfg.scriptUrl;
    s.onerror = function () { /* Fail silently without breaking game */ };
    document.body.appendChild(s);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", function () {
      loadAdSense();
      loadAdsterra();
    });
  } else {
    loadAdSense();
    loadAdsterra();
  }
})();
