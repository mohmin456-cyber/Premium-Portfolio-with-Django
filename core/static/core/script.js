/* ═══════════════════════════════════════════════
   MD MINHAJUR RAHMAN — Portfolio script.js
   ═══════════════════════════════════════════════ */
'use strict';

/* ── Nav scroll shadow ── */
const navbar = document.getElementById('navbar');
const sections = document.querySelectorAll('section[id]');

function onScroll() {
  navbar.classList.toggle('scrolled', window.scrollY > 20);
  let current = '';
  sections.forEach(s => { if (window.scrollY >= s.offsetTop - 100) current = s.id; });
  document.querySelectorAll('.nav__links a').forEach(a => {
    a.classList.toggle('active', a.getAttribute('href') === `#${current}`);
  });
}
window.addEventListener('scroll', onScroll, { passive: true });
onScroll();

/* ── Hamburger ── */
const hamburger = document.getElementById('hamburger');
const navLinks  = document.getElementById('navLinks');
hamburger.addEventListener('click', () => {
  const open = navLinks.classList.toggle('open');
  hamburger.classList.toggle('open', open);
});
navLinks.querySelectorAll('a').forEach(a => {
  a.addEventListener('click', () => {
    navLinks.classList.remove('open');
    hamburger.classList.remove('open');
  });
});

/* ── Smooth scroll ── */
document.querySelectorAll('a[href^="#"]').forEach(a => {
  a.addEventListener('click', e => {
    const t = document.querySelector(a.getAttribute('href'));
    if (t) { e.preventDefault(); t.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  });
});

/* ── Scroll reveal ── */
const revealEls = document.querySelectorAll(
  '.bento__card, .service-card, .project-card, .why__card, .testimonial, .contact__link'
);
revealEls.forEach(el => el.classList.add('reveal'));
const revealObs = new IntersectionObserver((entries) => {
  entries.forEach((entry, i) => {
    if (entry.isIntersecting) {
      const siblings = [...entry.target.parentElement.children].filter(c => c.classList.contains('reveal'));
      const idx = siblings.indexOf(entry.target);
      entry.target.style.transitionDelay = `${idx * 0.07}s`;
      entry.target.classList.add('visible');
      revealObs.unobserve(entry.target);
    }
  });
}, { threshold: 0.1 });
revealEls.forEach(el => revealObs.observe(el));

/* ── Toast helper ── */
const toastEl = document.getElementById('toast');
function showToast(msg, duration = 4000) {
  toastEl.textContent = msg;
  toastEl.classList.add('show');
  setTimeout(() => toastEl.classList.remove('show'), duration);
}

/* ── Django messages → toast ── */
document.querySelectorAll('.form__alert--success').forEach(el => {
  showToast('✅ ' + el.textContent.trim());
});

/* ── Contact form ── */
const contactForm = document.getElementById('contactForm');
if (contactForm) {
  contactForm.addEventListener('submit', function(e) {
    const required = ['name', 'email', 'subject', 'message'];
    let valid = true;
    required.forEach(name => {
      const field = contactForm.querySelector(`[name="${name}"]`);
      if (field && !field.value.trim()) {
        field.style.borderColor = '#f87171';
        field.addEventListener('input', () => field.style.borderColor = '', { once: true });
        valid = false;
      }
    });
    if (!valid) { e.preventDefault(); showToast('⚠️ Please fill in all required fields.'); }
  });
}

/* ── Capsule hover ripple ── */
document.querySelectorAll('.capsule').forEach(cap => {
  cap.addEventListener('mouseenter', () => cap.style.transform = 'translateY(-3px) scale(1.04)');
  cap.addEventListener('mouseleave', () => cap.style.transform = '');
});

/* ── Skip to content ── */
const skip = document.createElement('a');
skip.href = '#about';
skip.textContent = 'Skip to content';
Object.assign(skip.style, {
  position: 'fixed', top: '-999px', left: '1rem', zIndex: '9999',
  padding: '.5rem 1rem', background: 'var(--cyan-500)', color: '#000',
  borderRadius: '8px', fontWeight: '600', transition: 'top .2s'
});
skip.addEventListener('focus', () => skip.style.top = '1rem');
skip.addEventListener('blur',  () => skip.style.top = '-999px');
document.body.prepend(skip);

/* ── Print: expand all ── */
window.addEventListener('beforeprint', () => {
  document.querySelectorAll('.reveal').forEach(el => el.classList.add('visible'));
});