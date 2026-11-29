/* Shared UI layer: nav, hero waveform, count-up stats, scroll progress, chart draw-in. Content never depends on it. */
(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const page = (location.pathname.split('/').pop() || 'index.html').replace(/[?#].*$/, '') || 'index.html';
  const LINKS = [['index.html#energy', 'Power & energy'], ['energy.html', 'EPM'], ['automation.html', 'Automation'], ['samast.html', 'SAMAST'], ['renewables.html', 'Renewables'], ['index.html#discover', 'Case study'], ['index.html#projects', 'Earlier work'], ['index.html#contact', 'Contact'], ['resume.html', 'Resume']];

  // 1. Sticky glass nav
  const nav = document.createElement('nav');
  nav.className = 'topnav'; nav.setAttribute('aria-label', 'Portfolio');
  nav.innerHTML = `<div class="in"><a class="brand" href="index.html"><i>AB</i><span>Aayush Bhasker</span></a><div class="links">${LINKS.map(([h, t]) => `<a href="${h}"${h === page ? ' aria-current="page"' : ''}>${t}</a>`).join('')}</div></div><div class="progress"></div>`;
  document.body.prepend(nav);
  const bar = nav.querySelector('.progress');
  const onScroll = () => { const h = document.documentElement; bar.style.setProperty('--p', Math.min(1, h.scrollTop / Math.max(1, h.scrollHeight - h.clientHeight))); };
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  // 1b. Contact strip on project pages (home page has the full section)
  const foot = document.querySelector('footer.band');
  if (foot && !document.getElementById('contact')) {
    const c = document.createElement('section'); c.className = 'band contact'; c.id = 'contact';
    c.innerHTML = `<div class="wrap cstrip"><div><span class="eyebrow" style="margin-bottom:12px">Contact</span><b>Like what you see? Let’s talk.</b><p class="note" style="margin:6px 0 0;color:#a3afcc">Aayush Bhasker · Business Analyst · Delhi, India</p></div><div class="chips"><a class="btn primary" href="mailto:aayush.bhasker11@gmail.com?subject=Business%20Analyst%20opportunity">Email aayush.bhasker11@gmail.com</a><a class="btn ghost" href="tel:+918310681682">Call +91 83106 81682</a><a class="btn ghost" href="resume.html">View resume</a></div></div>`;
    foot.before(c);
  }
  // Copy buttons
  document.addEventListener('click', async e => {
    const b = e.target.closest('[data-copy]'); if (!b) return;
    const t = b.querySelector('span') || b, prev = t.textContent;
    try { await navigator.clipboard.writeText(b.dataset.copy); t.textContent = 'Copied'; b.classList.add('ok'); } catch (_) { t.textContent = 'Select to copy'; }
    setTimeout(() => { t.textContent = prev; b.classList.remove('ok'); }, 1800);
  });

  // 2. Hero 50 Hz waveform: three sine traces drifting at different speeds
  const hero = document.querySelector('header.band');
  if (hero) {
    const fx = document.createElement('div'); fx.className = 'hero-fx'; fx.setAttribute('aria-hidden', 'true');
    const W = 2400, H = 400, wave = (amp, per, y0, ph) => { let d = ''; for (let x = 0; x <= W; x += 8) d += `${x ? 'L' : 'M'}${x} ${(y0 + amp * Math.sin((x / per) * 2 * Math.PI + ph)).toFixed(1)}`; return d; };
    const tr = [[46, 300, 150, 0, '#2f6bff', .9], [30, 400, 210, 1.4, '#19c3e6', .6], [22, 600, 260, 2.6, '#ffb400', .45]];
    fx.innerHTML = `<svg viewBox="0 0 1200 ${H}" preserveAspectRatio="none">${tr.map(([a, p, y, ph, c, o]) => `<g><path d="${wave(a, p, y, ph)}" stroke="${c}" stroke-opacity="${o}"/></g>`).join('')}</svg>`;
    hero.prepend(fx);
  }

  // 3. Count-up for headline numbers (first number in each stat)
  const countUp = el => {
    const m = el.textContent.match(/^([^\d]*)([\d,]+(?:\.\d+)?)(.*)$/s); if (!m) return;
    const [, pre, numS, post] = m, target = parseFloat(numS.replace(/,/g, '')), dec = (numS.split('.')[1] || '').length, indian = numS.includes(',');
    if (!isFinite(target) || target === 0) return;
    const fmt = v => indian ? v.toLocaleString('en-IN', { minimumFractionDigits: dec, maximumFractionDigits: dec }) : v.toFixed(dec);
    const t0 = performance.now(), dur = 1300, orig = el.textContent; let last = orig;
    const step = t => { if (el.textContent !== last) return; // page re-rendered it: stop
      const k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 3);
      last = el.textContent = k < 1 ? pre + fmt(target * e) + post : orig;
      if (k < 1) requestAnimationFrame(step); };
    requestAnimationFrame(step);
  };

  // 4. Draw-in for chart lines on first paint
  const drawIn = () => document.querySelectorAll('.fig svg path[fill="none"]:not([stroke-dasharray])').forEach((p, i) => {
    try { const L = p.getTotalLength(); if (!L) return; p.animate([{ strokeDasharray: `${L}`, strokeDashoffset: L }, { strokeDasharray: `${L}`, strokeDashoffset: 0 }], { duration: 1400, delay: 150 + i * 120, easing: 'cubic-bezier(.2,.7,.2,1)', fill: 'none' }); } catch (e) {}
  });

  // 5. Reveal-on-scroll that never hides content: each block is visible by default and only animates as it first enters.
  if (!reduce && 'IntersectionObserver' in window) {
    const seen = new WeakSet();
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (!e.isIntersecting || seen.has(e.target)) return; seen.add(e.target); io.unobserve(e.target);
      if (e.boundingClientRect.top < innerHeight * 0.6 && performance.now() < 1500) return; // already on screen at load
      e.target.animate([{ opacity: 0, transform: 'translateY(22px)' }, { opacity: 1, transform: 'none' }], { duration: 700, easing: 'cubic-bezier(.2,.7,.2,1)' });
    }), { rootMargin: '0px 0px -8% 0px' });
    document.querySelectorAll('.sec .wrap > *, .sec .card').forEach(el => io.observe(el));
  }

  if (!reduce) {
    addEventListener('load', () => setTimeout(() => {
      document.querySelectorAll('header.band .fact b, header.band .kpi b').forEach(countUp);
      drawIn();
    }, 120));
  }
})();
