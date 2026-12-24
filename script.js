// Small interactive enhancements: scroll reveal, header shrink, theme toggle,
// mobile nav, typing effect, and scroll progress

(function(){
  const q = s => Array.from(document.querySelectorAll(s));

  // Scroll reveal using IntersectionObserver
  const reveals = q('.reveal');
  if(reveals.length && 'IntersectionObserver' in window){
    const io = new IntersectionObserver((entries)=>{
      entries.forEach(e=>{
        if(e.isIntersecting){
          // apply optional stagger if provided via data-delay or computed index
          const el = e.target;
          if(!el.style.transitionDelay){
            const idx = Array.prototype.indexOf.call(reveals, el);
            el.style.transitionDelay = (idx * 80) + 'ms';
          }
          el.classList.add('in-view');
          io.unobserve(el);
        }
      });
    // A ratio threshold never fires for sections taller than the viewport divided by the ratio
    // (the projects section is ~9000px tall on phones), so trigger on the first visible pixels.
    },{threshold:0, rootMargin:'0px 0px -60px 0px'});
    reveals.forEach(r=>io.observe(r));
  } else {
    // fallback
    reveals.forEach((r, i)=>{ r.style.transitionDelay = (i*40)+'ms'; r.classList.add('in-view') });
  }

  // Header shrink on scroll (rAF-throttled)
  const header = document.querySelector('.site-header');
  const onScroll = ()=>{
    const y = window.scrollY || window.pageYOffset;
    if(!header) return; // the /connect card has no site header
    if(y>40) header.classList.add('scrolled'); else header.classList.remove('scrolled');
  };

  // NOTE: removed JS-based double-handling of in-page anchors. Rely on
  // CSS `html { scroll-behavior: smooth }` and `scroll-margin-top` in CSS
  // for header offset. Do not re-add JS scrolling logic.

  /* Scroll progress bar */
  const prog = document.getElementById('scroll-progress');
  function updateProgress(){
    const h = document.documentElement.scrollHeight - window.innerHeight;
    const pct = h>0 ? (window.scrollY / h) * 100 : 0;
    // prog may be absent on pages that don't include the scroll-progress element (e.g. resume)
    if (prog) {
      prog.style.width = Math.min(100, Math.max(0,pct)) + '%';
    }
  }

  /* requestAnimationFrame throttling for scroll-driven work */
  let _tick = false;
  const _onScrollRaf = () => {
    if (!_tick) {
      _tick = true;
      requestAnimationFrame(() => { onScroll(); updateProgress(); _tick = false; });
    }
  };
  window.addEventListener('scroll', _onScrollRaf, {passive:true});
  // initial sync
  onScroll();
  updateProgress();

  /* --- Additional motion: floating blobs and parallax --- */
  function createBlobs(){
    const hero = document.querySelector('.hero');
    if(!hero) return;
    const container = document.createElement('div');
    container.className = 'blobs';
    const b1 = document.createElement('div'); b1.className='blob b1';
    const b2 = document.createElement('div'); b2.className='blob b2';
    const b3 = document.createElement('div'); b3.className='blob b3';
    container.appendChild(b1); container.appendChild(b2); container.appendChild(b3);
    hero.appendChild(container);
    // slight parallax movement tied to mouse: only nudge the header social
    // element (blob CSS animation wins for blobs). Throttle with rAF.
    let mbTick = false;
    let _mx = 0, _my = 0;
    window.addEventListener('mousemove', (ev)=>{
      _mx = (ev.clientX / window.innerWidth) - 0.5;
      _my = (ev.clientY / window.innerHeight) - 0.5;
      if(!mbTick){
        mbTick = true;
        requestAnimationFrame(()=>{
          const social = document.querySelector('.site-header .social');
          if(social) social.style.transform = `translate3d(${_mx*6}px, ${_my*4}px, 0)`;
          mbTick = false;
        });
      }
    });
  }

  // initialize blobs after a small delay so hero sizing stabilizes
  window.addEventListener('load', ()=>setTimeout(createBlobs,160));

  /* Typing effect for hero */
  function typeLoop(el){
    if(!el) return;
    let words = [];
    try{ words = JSON.parse(el.dataset.words) }catch(e){}
    // skip empty words to avoid zero-length loops
    words = words.filter(w => typeof w === 'string' && w.trim().length > 0);
    if(!words.length) return;
    let i=0, pos=0, forward=true;
    const step = ()=>{
      const word = words[i%words.length];
      if(forward){
        pos++;
        el.textContent = word.slice(0,pos);
        if(pos===word.length){
          // pulse hero title briefly
          const ht = document.querySelector('.hero-title');
          if(ht){ ht.classList.add('pop'); setTimeout(()=>ht.classList.remove('pop'),700) }
          forward=false; setTimeout(step, 900); return }
      } else {
        pos--;
        el.textContent = word.slice(0,pos);
        if(pos===0){ forward=true; i++; setTimeout(step, 220); return }
      }
      setTimeout(step, forward?60:30);
    };
    step();
  }
  typeLoop(document.getElementById('typed'));

  /* Theme toggle (persist in localStorage) + mobile nav toggle */
  const themeBtn = document.getElementById('theme-toggle');
  // Same line icons as MOON_ICON in tools/build.py: the moon offers dark mode, the sun offers light mode
  const MOON_SVG = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>';
  const SUN_SVG = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/></svg>';
  function _safeGetItem(k){ try{ return window.localStorage.getItem(k) }catch(e){ return null } }
  function _safeSetItem(k,v){ try{ window.localStorage.setItem(k,v) }catch(e){} }
  function setTheme(t){
    document.documentElement.setAttribute('data-theme', t);
    if(themeBtn) themeBtn.innerHTML = t==='light' ? MOON_SVG : SUN_SVG;
    _safeSetItem('site-theme', t);
    if (window.Cal && window.Cal.loaded) window.Cal('ui', { theme: t });  // keep an open Cal.com embed in step
    const askFrame = document.querySelector('.ask-frame iframe');  // and the assistant, once it exists
    if (askFrame && askFrame.contentWindow) askFrame.contentWindow.postMessage({ type: 'theme', value: t }, new URL(askFrame.src).origin);
  }
  const saved = _safeGetItem('site-theme') || (window.matchMedia && window.matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark');
  setTheme(saved);
  if(themeBtn){ themeBtn.addEventListener('click', ()=> setTheme(document.documentElement.getAttribute('data-theme')==='light'?'dark':'light')) }

  // Announcement bar (tools/build.py ap_bar): × hides it for 30 days (AP_BAR_DAYS) by storing the time under its versioned key. If storage fails
  // it is hidden for this page only. The inline script in <head> reads the same key so a dismissed bar never flashes.
  const apBar = document.getElementById('ap-bar');
  const apClose = apBar && apBar.querySelector('.ap-bar-x');
  const apLink = apBar && apBar.querySelector('a');
  // The AgenTack bar's events keep the project's old name, so GA4 history and the key event stay in one piece.
  // agentpages_banner_click / _dismiss to GA4 and Clarity, through the setup at the end of this file (so the same rules:
  // every visit, never on localhost). Fire-and-forget: nothing waits for it, and if either tool is blocked or not loaded
  // the call is skipped. device follows the bar's own phone breakpoint (styles.css), i.e. which text the visitor saw.
  function apTrack(name) {
    try {
      const root = document.documentElement;
      const params = { language: root.lang || 'en', theme: root.getAttribute('data-theme') === 'light' ? 'light' : 'dark',
                       device: window.matchMedia && window.matchMedia('(max-width:600px)').matches ? 'mobile' : 'desktop' };
      if (typeof window.gtag === 'function') window.gtag('event', name, params);
      if (typeof window.clarity === 'function') {
        window.clarity('event', name);
        window.clarity('set', name, [params.language, params.theme, params.device]);
      }
    } catch (e) {}
  }
  if (apLink) apLink.addEventListener('click', () => apTrack('agentpages_banner_click'));
  if (apClose) apClose.addEventListener('click', () => {
    apTrack('agentpages_banner_dismiss');
    const hadFocus = document.activeElement === apClose;
    document.documentElement.classList.add('ap-bar-off');
    _safeSetItem(apBar.dataset.key, Date.now());
    const logo = document.querySelector('.site-header .logo');  // keep keyboard focus on the page, not on <body>
    if (hadFocus && logo) logo.focus();
  });

  // Cal.com booking (SITE["booking_url"] in tools/content.py). "Book a call" links are plain links (#book on home
  // pages, cal.com in a new tab elsewhere); the only embed is the inline calendar in the home "Work with me" section,
  // whose script loads when that section scrolls into view. There is no popup.
  const calTheme = () => document.documentElement.getAttribute('data-theme') === 'light' ? 'light' : 'dark';
  const loadCal = () => {
    if (!window.Cal) {
      (function (C, A, L) { const p = (a, ar) => { a.q.push(ar); }; const d = C.document; C.Cal = C.Cal || function () { const cal = C.Cal; const ar = arguments; if (!cal.loaded) { cal.ns = {}; cal.q = cal.q || []; d.head.appendChild(d.createElement('script')).src = A; cal.loaded = true; } if (ar[0] === L) { const api = function () { p(api, arguments); }; const namespace = ar[1]; api.q = api.q || []; if (typeof namespace === 'string') { cal.ns[namespace] = cal.ns[namespace] || api; p(cal.ns[namespace], ar); p(cal, ['initNamespace', namespace]); } else p(cal, ar); return; } p(cal, ar); }; })(window, 'https://app.cal.com/embed/embed.js', 'init');
      window.Cal('init', { origin: 'https://cal.com' });
      window.Cal('ui', { theme: calTheme(), layout: 'month_view' });
    }
    return window.Cal;
  };
  const calBox = document.getElementById('book-inline');
  if (calBox && 'IntersectionObserver' in window) {
    const io = new IntersectionObserver(entries => {
      if (!entries.some(en => en.isIntersecting)) return;
      io.disconnect();
      loadCal()('inline', { elementOrSelector: calBox, calLink: calBox.dataset.bookingLink, config: { layout: 'month_view', theme: calTheme() } });
      calBox.classList.replace('is-waiting', 'is-loaded');
    }, { rootMargin: '0px 0px 120px 0px' });
    calBox.classList.add('is-waiting');  // reserves the calendar's height (styles.css)
    io.observe(calBox);
  }

  // "Ask about me": the home #ask section embeds the Hugging Face Space (it loads a ~25 MB model). The iframe is
  // created only when the section is about to scroll into view or the floating button is clicked, so nothing is
  // requested from Hugging Face before then. The Space reports its height with postMessage.
  const askSec = document.getElementById('ask');
  const askBox = askSec && askSec.querySelector('.ask-frame');
  const askOrigin = askBox ? new URL(askBox.dataset.src).origin : '';
  let askIframe = null, askReady = false, askShown = false, askSlowTimer = 0;
  // Loading state: a skeleton of the embed is shown until the Space reports its height (its first "ask-height"
  // message, which means it has rendered; the iframe "load" event fires earlier). After 15 s without a message, a
  // link to open the Space directly appears and the iframe is shown as it is.
  const askSlow = askBox && askBox.querySelector('.ask-slow');
  if (askBox) { askBox.classList.add('is-waiting'); askBox.setAttribute('aria-busy', 'true'); }
  const askReadyNow = () => {
    if (askShown) return;
    askShown = true;
    clearTimeout(askSlowTimer);
    askBox.classList.remove('is-slow');
    askBox.classList.add('is-ready');
    askBox.removeAttribute('aria-busy');
    if (askSlow) askSlow.hidden = true;
  };
  const loadAsk = () => {
    if (askIframe || !askBox) return askIframe;
    const src = new URL(askBox.dataset.src);
    src.searchParams.set('theme', document.documentElement.getAttribute('data-theme') === 'light' ? 'light' : 'dark');
    askIframe = document.createElement('iframe');
    askIframe.src = src.href;
    askIframe.title = askBox.dataset.title;
    askIframe.allow = 'clipboard-write';
    askIframe.addEventListener('load', () => { askReady = true; }, { once: true });
    askBox.appendChild(askIframe);
    askBox.classList.add('is-loaded');
    askSlowTimer = setTimeout(() => {
      if (askShown) return;
      askBox.classList.add('is-slow');
      if (askSlow) askSlow.hidden = false;
    }, 15000);
    return askIframe;
  };
  window.addEventListener('message', e => {
    if (!askIframe || e.origin !== askOrigin || e.source !== askIframe.contentWindow) return;
    const d = e.data;
    if (d && d.type === 'ask-height') {
      const h = Number(d.value);
      if (h > 0 && h < 20000) askIframe.style.height = Math.ceil(h) + 'px';
      askReadyNow();
    }
  });
  const askBtn = document.querySelector('[data-ask-jump]');
  if (askSec && 'IntersectionObserver' in window) {
    const near = new IntersectionObserver(entries => {
      if (entries.some(en => en.isIntersecting)) { loadAsk(); near.disconnect(); }
    }, { rootMargin: '400px 0px' });
    near.observe(askSec);
    if (askBtn) {  // fade the floating button out while at least ~30% of the section is in view
      new IntersectionObserver(entries => {
        const en = entries[entries.length - 1];
        const on = en.isIntersecting && en.intersectionRatio >= 0.3;
        askBtn.classList.toggle('is-hidden', on);
        askBtn.toggleAttribute('aria-hidden', on);
        askBtn.tabIndex = on ? -1 : 0;
      }, { threshold: [0, 0.3] }).observe(askSec);
    }
  } else if (askSec) {
    loadAsk();
  }
  if (askBtn && askSec) {
    askBtn.addEventListener('click', e => {
      e.preventDefault();
      const f = loadAsk();
      const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      const aim = () => askSec.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
      aim();
      // Content above #ask can still grow on the way down (the Cal.com calendar loads as the scroll passes it), which
      // would leave the first click short. Re-aim whenever #ask moves, until the user scrolls themselves or 4 s pass.
      if ('ResizeObserver' in window) {
        const docTop = () => askSec.getBoundingClientRect().top + window.scrollY;
        let last = docTop();
        const ro = new ResizeObserver(() => { const t = docTop(); if (Math.abs(t - last) > 1) { last = t; aim(); } });
        const inputs = ['wheel', 'touchstart', 'keydown'];
        const stop = () => { ro.disconnect(); clearTimeout(timer); inputs.forEach(ev => window.removeEventListener(ev, stop)); };
        const timer = setTimeout(stop, 4000);
        inputs.forEach(ev => window.addEventListener(ev, stop, { passive: true }));
        ro.observe(document.body);
      }
      if (history.replaceState) history.replaceState(null, '', '#ask');
      const focus = () => f.focus({ preventScroll: true });
      if (askReady) setTimeout(focus, reduce ? 0 : 500); else f.addEventListener('load', focus, { once: true });
    });
  }

  // Mobile nav toggle (button added in HTML). Toggles `#site-nav.open` and updates aria state.
  (function(){
    const navToggle = document.getElementById('nav-toggle');
    const siteNav = document.getElementById('site-nav');
    if(!navToggle || !siteNav) return;
    navToggle.addEventListener('click', ()=>{
      const expanded = navToggle.getAttribute('aria-expanded') === 'true';
      navToggle.setAttribute('aria-expanded', String(!expanded));
      siteNav.classList.toggle('open', !expanded);
    });
    // close on link click
    Array.from(siteNav.querySelectorAll('a')).forEach(a=> a.addEventListener('click', ()=>{ siteNav.classList.remove('open'); navToggle.setAttribute('aria-expanded','false'); }));
    // close when clicking outside
    document.addEventListener('click', (e)=>{ if(!siteNav.contains(e.target) && !navToggle.contains(e.target)){ siteNav.classList.remove('open'); navToggle.setAttribute('aria-expanded','false'); } });
  })();

  // Handle featured project images: hide fallback when image loads, hide broken images on error.
  q('.img-placeholder .img-src').forEach(img => {
    const fallback = img.parentElement && img.parentElement.querySelector('.img-fallback');
    if (img.complete) {
      if (img.naturalWidth && img.naturalHeight) {
        if (fallback) fallback.style.display = 'none';
      } else {
        img.style.display = 'none';
      }
    } else {
      img.addEventListener('load', ()=>{ if (fallback) fallback.style.display = 'none'; });
      img.addEventListener('error', ()=>{ img.style.display = 'none'; });
    }
  });
  // Project "Read more" toggles: show/hide the full Problem / Solution / Impact details in place.
  q('.proj-more').forEach(btn => {
    const panel = document.getElementById(btn.getAttribute('aria-controls'));
    const label = btn.querySelector('span');
    if (!panel) return;
    btn.addEventListener('click', () => {
      const open = btn.getAttribute('aria-expanded') === 'true';
      btn.setAttribute('aria-expanded', String(!open));
      panel.hidden = open;
      if (label) label.textContent = open ? 'Read more' : 'Show less';
    });
  });

  // "Connect" buttons (header and footer): open the social links panel on click/tap (hover is CSS-only).
  q('.connect').forEach(wrap => {
    const btn = wrap.querySelector('.connect-btn');
    if (!btn) return;
    const setOpen = open => { wrap.classList.toggle('open', open); btn.setAttribute('aria-expanded', String(open)); };
    btn.addEventListener('click', () => setOpen(!wrap.classList.contains('open')));
    document.addEventListener('click', e => { if (!wrap.contains(e.target)) setOpen(false); });
    document.addEventListener('keydown', e => {
      if (e.key === 'Escape' && wrap.classList.contains('open')) { setOpen(false); btn.focus(); }
    });
  });

  // Pill nav: mark the link for the section currently in view.
  (function(){
    const links = q('.nav-pill a[data-section]');
    if (!links.length) return;
    const sections = links.map(a => a.dataset.section === 'top' ? null : document.getElementById(a.dataset.section));
    let ticking = false;
    const update = () => {
      ticking = false;
      const y = 140;
      let active = 0;
      sections.forEach((s, i) => { if (s && s.getBoundingClientRect().top <= y) active = i; });
      links.forEach((a, i) => { if (i === active) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
    };
    window.addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
    update();
  })();

  // Resume phone number: kept out of the HTML (so search engines and scrapers don't index it) and
  // decoded only when a visitor clicks "Show phone" or prints / saves the page as PDF.
  const revealPhones = () => q('.rs-phone[data-p]').forEach(btn => {
    let n = '';
    try { n = atob(btn.dataset.p).split('').reverse().join(''); } catch (e) { return; }
    const a = document.createElement('a');
    a.href = 'tel:' + n;
    a.innerHTML = btn.querySelector('svg') ? btn.querySelector('svg').outerHTML : '';
    const label = document.createElement('span');
    label.textContent = n.replace(/^(\+\d{3})(\d{2})(\d{3})(\d+)$/, '$1 $2 $3 $4');
    a.appendChild(label);
    btn.replaceWith(a);
  });
  q('.rs-phone[data-p]').forEach(b => b.addEventListener('click', revealPhones));
  window.addEventListener('beforeprint', revealPhones);

  // resume.html?version=short: the short resume (tools/make-pdf.mjs prints it to /Amir_Zare_Resume.pdf).
  if (new URLSearchParams(location.search).get('version') === 'short') document.body.classList.add('rs-short');

  // Resume "Save as PDF" button: opens the browser print dialog (print styles lay out an A4 page).
  q('[data-print]').forEach(b => b.addEventListener('click', () => { revealPhones(); window.print(); }));

  // /connect: "Show my QR" opens a full-screen QR (tap outside or Close to dismiss).
  const qrDialog = document.getElementById('cn-qr');
  if (qrDialog && qrDialog.showModal) {
    q('[data-qr-open]').forEach(b => b.addEventListener('click', () => qrDialog.showModal()));
    qrDialog.addEventListener('click', e => { if (e.target === qrDialog) qrDialog.close(); });
    // Two codes: "page" opens /connect; "contact" is a vCard that phones offer to "Add contact" (no download).
    const modes = {
      page: { src: '/images/qr-connect.svg', alt: 'QR code linking to amirzare.com/connect', kicker: 'Scan to connect', url: 'amirzare.com/connect' },
      contact: { src: '/images/qr-contact.svg', alt: 'QR code that adds Amir Zare to your contacts', kicker: 'Scan to save my contact', url: 'Adds me to your contacts' }
    };
    const qrImg = document.getElementById('cn-qr-img');
    const setMode = mode => {
      const m = modes[mode]; if (!m || !qrImg) return;
      qrImg.src = m.src; qrImg.alt = m.alt;
      // Translated pages put their wording on the switch buttons (data-kicker / data-caption).
      const btn = document.querySelector('[data-qr-mode="' + mode + '"]');
      document.getElementById('cn-qr-kicker').textContent = (btn && btn.dataset.kicker) || m.kicker;
      document.getElementById('cn-qr-url').textContent = (btn && btn.dataset.caption) || m.url;
      q('[data-qr-mode]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.qrMode === mode)));
    };
    q('[data-qr-mode]').forEach(b => b.addEventListener('click', () => setMode(b.dataset.qrMode)));
    qrDialog.addEventListener('close', () => setMode('page')); // always reopen on the page QR
  }
  // /connect "Save my contact": the smoothest path per device, never a visible download on phones.
  //  - Android: an intent link opens the Contacts app's "Create contact" screen, prefilled (falls back to the .vcf).
  //  - iPhone/iPad: open the .vcf without `download`, so Safari shows the contact card with "Create New Contact".
  //  - Computers: keep the normal .vcf download.
  q('[data-save-contact]').forEach(btn => {
    const ua = navigator.userAgent || '';
    const isAndroid = /Android/i.test(ua);
    const isIOS = /iPhone|iPad|iPod/i.test(ua) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
    if (isIOS) { btn.removeAttribute('download'); return; }
    if (!isAndroid) return;
    btn.addEventListener('click', e => {
      let phone = '';
      try { phone = atob(btn.dataset.p).split('').reverse().join(''); } catch (err) { return; } // fall back to the .vcf
      const fallback = new URL(btn.getAttribute('href'), location.href).href;
      const extras = {
        'S.name': 'Amir Zare', 'S.phone': phone, 'i.phone_type': '2', 'S.email': 'info@amirzare.com', 'i.email_type': '2',
        'S.company': 'DataLayer', 'S.job_title': 'AI & Data Engineer, Founder of DataLayer',
        'S.notes': 'Website: amirzare.com\nTelegram: t.me/MrProgrammingX\nLinkedIn: linkedin.com/in/binahayat00\nGitHub: github.com/mrprogrammingx',
        'S.browser_fallback_url': fallback
      };
      const parts = Object.entries(extras).map(([k, v]) => k + '=' + (k[0] === 'i' ? v : encodeURIComponent(v)));
      e.preventDefault();
      location.href = 'intent:#Intent;action=android.intent.action.INSERT;type=vnd.android.cursor.dir/raw_contact;' + parts.join(';') + ';end';
    });
  });

  // /connect?from=talk (or any ?from=...) greets people who scanned a QR on a slide, badge or card.
  const hello = document.getElementById('cn-hello');
  if (hello) {
    const from = new URLSearchParams(location.search).get('from');
    const d = hello.dataset; // translated greetings come from data-talk / data-workshop / data-default
    const msgs = { talk: d.talk || 'Thanks for coming to my talk 👋', workshop: d.workshop || 'Great to have you in the workshop 👋' };
    if (from) { hello.textContent = msgs[from] || d.default || 'Nice to meet you 👋'; hello.hidden = false; }
  }

  // Language menu: close when clicking elsewhere or pressing Escape.
  q('.lang-sw').forEach(sw => {
    document.addEventListener('click', e => { if (!sw.contains(e.target)) sw.open = false; });
    document.addEventListener('keydown', e => { if (e.key === 'Escape') sw.open = false; });
  });

  // Lightweight YouTube: only the thumbnail loads; the player (privacy-enhanced youtube-nocookie) loads on click.
  q('.yt-lite[data-yt]').forEach(btn => btn.addEventListener('click', () => {
    const f = document.createElement('iframe');
    f.src = 'https://www.youtube-nocookie.com/embed/' + btn.dataset.yt + '?autoplay=1&rel=0&modestbranding=1&playsinline=1';
    f.title = btn.getAttribute('aria-label') || 'Video';
    f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
    f.allowFullscreen = true;
    f.className = 'yt-frame' + (btn.classList.contains('yt-short') ? ' yt-short-frame' : ''); // Shorts stay vertical
    btn.replaceWith(f);
  }));

  // Analytics: Google Analytics + Microsoft Clarity on every visit (disclosed in /privacy/).
  // Separate from DataLayer's properties (G-T0G4NJLZD9 / xxak9he4pz). Never runs on localhost.
  (function () {
    const GA_ID = 'G-3JQFRE2BH6', CLARITY_ID = 'zf11vbtia6';
    if (/^(localhost|127\.0\.0\.1|\[::1\])$/.test(location.hostname) || location.protocol === 'file:') return;
    const s = document.createElement('script'); s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID;
    document.head.appendChild(s);
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag('js', new Date());
    window.gtag('config', GA_ID);
    (function (c, l, a, r, i, tg, y) {
      c[a] = c[a] || function () { (c[a].q = c[a].q || []).push(arguments); };
      tg = l.createElement(r); tg.async = 1; tg.src = 'https://www.clarity.ms/tag/' + i;
      y = l.getElementsByTagName(r)[0]; y.parentNode.insertBefore(tg, y);
    })(window, document, 'clarity', 'script', CLARITY_ID);
    try { localStorage.removeItem('analytics-consent'); } catch (e) {} // from the earlier consent banner
  })();

  // small enhancement: current year (used by all pages)
  (function setYear() {
    try {
      var el = document.getElementById('year');
      if (el) el.textContent = new Date().getFullYear();
    } catch (e) {
      // no-op
      console.error('setYear error', e);
    }
  })();

})();
