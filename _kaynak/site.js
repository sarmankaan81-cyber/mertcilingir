document.addEventListener('DOMContentLoaded', () => {
  const dugme = document.querySelector('.mc-hamburger');
  const liste = document.getElementById('mc-gezinti');
  const kapat = () => { liste.classList.remove('mc-acik'); dugme.setAttribute('aria-expanded', 'false'); };
  if (dugme && liste) {
    dugme.addEventListener('click', () => dugme.setAttribute('aria-expanded', String(liste.classList.toggle('mc-acik'))));
    liste.addEventListener('click', (olay) => { if (olay.target.closest('a')) kapat(); });
  }
  const yil = document.querySelector('[data-yil]');
  if (yil) yil.textContent = new Date().getFullYear();
});

// Şüpheli cihaz işareti: görünmeyen bağlantıya dokunan cihazın tıklamaları ölçüme gönderilmez.
const supheli = () => { try { return localStorage.getItem('mc_supheli') === 'evet'; } catch (_) { return false; } };
window.mcIsaretle = (olay) => {
  olay.preventDefault();
  try { localStorage.setItem('mc_supheli', 'evet'); } catch (_) {}
  (window.dataLayer = window.dataLayer || []).push({ event: 'supheli_tiklama' });
  return false;
};

// Ölçüm: yalnız data-olcum taşıyan gerçek arama ve WhatsApp bağlantıları.
// GTM'de "Özel etkinlik" tetikleyicisi: arama_tiklama, whatsapp_tiklama (tel:/wa.me bağlantı tetikleyicisi kullanmayın).
document.addEventListener('click', (olay) => {
  const bag = olay.target.closest && olay.target.closest('[data-olcum]');
  if (!bag) return;
  if (!supheli()) {
    (window.dataLayer = window.dataLayer || []).push({ event: bag.dataset.olcum, yer: bag.dataset.yer || '' });
    // Google Ads: dönüşüm etiketi tanımlıysa dönüşüm, değilse olay olarak gönderilir
    if (typeof window.gtag === 'function') {
      const hedef = (window.mcDonusum || {})[bag.dataset.olcum];
      if (hedef) window.gtag('event', 'conversion', { send_to: hedef });
      else window.gtag('event', bag.dataset.olcum, { yer: bag.dataset.yer || '' });
    }
  }
  if (typeof window.mcEtiketYukle === 'function') window.mcEtiketYukle();
}, true);
