// =========================================================
// SPORTFIT — shared interactivity
// =========================================================

document.addEventListener('DOMContentLoaded', () => {

  /* ---------- mobile nav toggle ---------- */
  const toggle = document.querySelector('.nav-toggle');
  const links  = document.querySelector('.nav-links');
  if (toggle && links) {
    toggle.addEventListener('click', () => {
      const open = links.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    links.querySelectorAll('a').forEach(a => {
      a.addEventListener('click', () => links.classList.remove('open'));
    });
  }

  /* ---------- scroll reveal ---------- */
  const revealEls = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && revealEls.length) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('in');
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.14, rootMargin: '0px 0px -40px 0px' });
    revealEls.forEach(el => io.observe(el));
  } else {
    revealEls.forEach(el => el.classList.add('in'));
  }

  /* ---------- live open/closed status ----------
     All branches currently run until 12 midnight, opening
     around 6 AM. Used to drive the hero status badge and
     any [data-live-status] elements on a branch page.       */
  const OPEN_HOUR  = 5;   // 5:00 AM (matches Sportfit ECC hours)
  const CLOSE_HOUR = 24;  // midnight

  function updateLiveStatus() {
    const now = new Date();
    const hour = now.getHours();
    const isOpen = hour >= OPEN_HOUR && hour < CLOSE_HOUR;

    document.querySelectorAll('[data-live-status]').forEach(el => {
      el.textContent = isOpen ? 'Open now' : 'Closed';
      el.classList.toggle('is-open', isOpen);
    });

    document.querySelectorAll('[data-live-dot]').forEach(el => {
      el.style.background = isOpen ? '#7EDB98' : '#FF6B5E';
      el.style.boxShadow = isOpen
        ? '0 0 6px 1px rgba(126,219,152,0.8)'
        : '0 0 6px 1px rgba(255,107,94,0.8)';
    });

    document.querySelectorAll('[data-clock]').forEach(el => {
      el.textContent = now.toLocaleTimeString('en-IN', { hour: '2-digit', minute: '2-digit' });
    });
  }
  updateLiveStatus();
  setInterval(updateLiveStatus, 30000);

  /* ---------- footer year ---------- */
  document.querySelectorAll('[data-year]').forEach(el => {
    el.textContent = new Date().getFullYear();
  });

  /* ---------- animated stat counters ---------- */
  const counters = document.querySelectorAll('[data-count-to]');
  if (counters.length && 'IntersectionObserver' in window) {
    const counterIO = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (!entry.isIntersecting) return;
        const el = entry.target;
        const target = parseFloat(el.dataset.countTo);
        const suffix = el.dataset.suffix || '';
        const duration = 900;
        const start = performance.now();
        function step(now) {
          const p = Math.min(1, (now - start) / duration);
          const eased = 1 - Math.pow(1 - p, 3);
          const val = target % 1 === 0 ? Math.round(target * eased) : (target * eased).toFixed(1);
          el.textContent = val + suffix;
          if (p < 1) requestAnimationFrame(step);
        }
        requestAnimationFrame(step);
        counterIO.unobserve(el);
      });
    }, { threshold: 0.5 });
    counters.forEach(el => counterIO.observe(el));
  }

});
