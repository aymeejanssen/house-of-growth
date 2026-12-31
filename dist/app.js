(() => {
  'use strict';
  const config = window.HOUSE_OF_GROWTH || {};
  const root = document.documentElement;
  const intro = document.querySelector('#intro');
  const film = document.querySelector('#brand-film');
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const mobileFilm = window.matchMedia('(max-width: 760px)');
  const hasFilm = Boolean(film && (config.videoDesktopUrl || config.videoMobileUrl));
  let introComplete = false;
  let introTimer;
  function playFilm() {
    if (hasFilm && introComplete && !reducedMotion) film.play().catch(() => {});
  }
  function finishIntro() {
    clearTimeout(introTimer);
    root.classList.remove('is-loading');
    intro.classList.add('is-finished');
    window.setTimeout(() => { intro.hidden = true; }, reducedMotion ? 0 : 1000);
    introComplete = true;
    playFilm();
  }
  document.querySelector('.intro-skip')?.addEventListener('click', finishIntro);
  document.querySelector('.replay-intro')?.addEventListener('click', () => {
    window.scrollTo({top: 0, behavior: 'instant'});
    intro.hidden = false;
    intro.classList.remove('is-finished');
    root.classList.add('is-loading');
    introComplete = false;
    film?.pause();
    introTimer = window.setTimeout(finishIntro, reducedMotion ? 100 : (config.introDuration || 2200));
  });
  if (intro) {
    introTimer = window.setTimeout(finishIntro, reducedMotion ? 100 : (config.introDuration || 2200));
    if (window.location.hash && window.location.hash !== '#home') finishIntro();
  }

  const header = document.querySelector('#header');
  const brandLogo = header.querySelector('.brand img');
  const mobileMenu = document.querySelector('#mobile-menu');
  const menuToggle = document.querySelector('.menu-toggle');
  let menuOpen = false;
  const serviceMenus = [...document.querySelectorAll('.nav-services')];
  function setServiceMenu(menu, open) {
    menu.querySelector('.services-toggle').setAttribute('aria-expanded', String(open));
    menu.querySelector('.services-dropdown').hidden = !open;
    menu.classList.toggle('is-open', open);
  }
  function closeServiceMenus() { serviceMenus.forEach(menu => setServiceMenu(menu, false)); }
  serviceMenus.forEach(menu => {
    const toggle = menu.querySelector('.services-toggle');
    toggle.addEventListener('click', () => {
      const opening = toggle.getAttribute('aria-expanded') !== 'true';
      closeServiceMenus();
      setServiceMenu(menu, opening);
    });
    menu.addEventListener('keydown', event => {
      if (event.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
        event.preventDefault();
        event.stopPropagation();
        setServiceMenu(menu, false);
        toggle.focus();
      }
    });
    menu.addEventListener('focusout', event => {
      if (!menu.contains(event.relatedTarget) && menu.classList.contains('nav-services-desktop')) setServiceMenu(menu, false);
    });
  });
  document.addEventListener('click', event => {
    serviceMenus.forEach(menu => { if (!menu.contains(event.target)) setServiceMenu(menu, false); });
  });
  function mobileFocusables() {
    return [...mobileMenu.querySelectorAll('a,button,summary')].filter(element =>
      !element.closest('[hidden]')
    );
  }
  function updateHeader() {
    const solid = !film || window.scrollY > window.innerHeight - 100;
    header.classList.toggle('is-solid', solid);
    const logoPath = solid && !menuOpen ? '/assets/logo-burgundy.png' : '/assets/logo-cream.png';
    if (brandLogo.getAttribute('src') !== logoPath) brandLogo.src = logoPath;
  }
  function setMenu(open) {
    if (!open) closeServiceMenus();
    menuOpen = open;
    menuToggle.setAttribute('aria-expanded', String(open));
    menuToggle.querySelector('.menu-label').textContent = open ? 'Sluiten' : 'Menu';
    mobileMenu.hidden = !open;
    mobileMenu.inert = !open;
    root.classList.toggle('menu-open', open);
    updateHeader();
    if (open) mobileFocusables()[0]?.focus();
  }
  menuToggle.addEventListener('click', () => setMenu(!menuOpen));
  mobileMenu.querySelectorAll('a').forEach(link => link.addEventListener('click', () => setMenu(false)));
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && menuOpen) { setMenu(false); menuToggle.focus(); }
    if (event.key === 'Tab' && menuOpen) {
      const links = mobileFocusables();
      const last = links[links.length - 1];
      if (!event.shiftKey && document.activeElement === last) { event.preventDefault(); menuToggle.focus(); }
      else if (event.shiftKey && document.activeElement === menuToggle) { event.preventDefault(); last.focus(); }
    }
  });
  window.addEventListener('scroll', updateHeader, {passive: true});
  window.addEventListener('resize', () => { if (window.innerWidth > 760 && menuOpen) setMenu(false); updateHeader(); });
  updateHeader();

  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (entry.isIntersecting) { entry.target.classList.add('is-visible'); observer.unobserve(entry.target); }
      });
    }, {threshold: 0.1});
    document.querySelectorAll('.reveal').forEach(element => observer.observe(element));
  } else document.querySelectorAll('.reveal').forEach(element => element.classList.add('is-visible'));

  document.querySelectorAll('.accordion details').forEach(detail => {
    detail.addEventListener('toggle', () => {
      if (detail.open) document.querySelectorAll('.accordion details').forEach(other => { if (other !== detail) other.open = false; });
    });
  });

  if (hasFilm) {
    function selectFilm() {
      film.hidden = true;
      film.muted = true;
      film.poster = mobileFilm.matches ? config.posterMobileUrl : config.posterDesktopUrl;
      film.src = mobileFilm.matches
        ? (config.videoMobileUrl || config.videoDesktopUrl)
        : (config.videoDesktopUrl || config.videoMobileUrl);
      film.load();
      playFilm();
    }
    film.addEventListener('playing', () => {
      film.hidden = false;
    });
    film.addEventListener('error', () => {
      film.hidden = true;
    });
    mobileFilm.addEventListener('change', selectFilm);
    selectFilm();
  }
  if (config.contactEmail && document.querySelector('#contact-details')) {
    const contact = document.querySelector('#contact-details');
    const address = document.createElement('a');
    address.href = `mailto:${config.contactEmail}`;
    address.textContent = config.contactEmail;
    contact.replaceChildren(address);
  }

  document.querySelectorAll('[data-case-gallery], [data-team-slider]').forEach(gallery => {
    const track = gallery.querySelector('.case-gallery-track, .team-grid');
    const slides = [...track.querySelectorAll('.case-gallery-slide, .team-member')];
    const controls = gallery.querySelector('.case-gallery-controls, .team-slider-controls');
    const prev = gallery.querySelector('.case-gallery-prev, .team-slider-prev');
    const next = gallery.querySelector('.case-gallery-next, .team-slider-next');
    const count = gallery.querySelector('.case-gallery-count, .team-slider-count');
    const isCase = gallery.matches('[data-case-gallery]');
    const videos = [...track.querySelectorAll('video')];
    if (!slides.length) return;
    let active = 0;
    let scheduled = false;
    let refreshPlayback = () => {};
    let cancelTransition = () => {};
    function updateGallery() {
      scheduled = false;
      const end = track.scrollWidth - track.clientWidth;
      const atEnd = !isCase && end > 1 && track.scrollLeft >= end - 2;
      active = atEnd ? slides.length - 1 : slides.reduce((best, slide, i) =>
        Math.abs(slide.offsetLeft - track.scrollLeft) < Math.abs(slides[best].offsetLeft - track.scrollLeft) ? i : best, 0);
      if (prev) prev.disabled = track.scrollLeft <= 2;
      if (next) next.disabled = isCase ? track.scrollLeft >= end - 2 : end <= 1 || slides.length < 2;
      count.textContent = (active + 1) + ' / ' + slides.length;
      controls.hidden = slides.length < 2 && !videos.length || !isCase && end <= 1;
      refreshPlayback();
    }
    function goTo(index, automatic = false) {
      cancelTransition();
      const target = Math.max(0, Math.min(slides.length - 1, index));
      const left = Math.min(slides[target].offsetLeft, track.scrollWidth - track.clientWidth);
      if (!automatic || reducedMotion) {
        track.scrollTo({left, behavior: reducedMotion ? 'instant' : 'smooth'});
        return;
      }
      const from = track.scrollLeft;
      const start = performance.now();
      let frame;
      const oldSnap = track.style.scrollSnapType;
      track.style.scrollSnapType = 'none';
      cancelTransition = () => {
        cancelAnimationFrame(frame);
        track.style.scrollSnapType = oldSnap;
        cancelTransition = () => {};
      };
      function animate(now) {
        const progress = Math.min((now - start) / 1100, 1);
        const eased = progress * progress * (3 - 2 * progress);
        track.scrollLeft = from + (left - from) * eased;
        if (progress < 1) frame = requestAnimationFrame(animate);
        else { cancelTransition(); updateGallery(); }
      }
      frame = requestAnimationFrame(animate);
    }
    prev?.addEventListener('click', () => goTo(active - 1));
    next?.addEventListener('click', () => goTo(isCase ? active + 1 : (active + 1) % slides.length));
    track.addEventListener('pointerdown', () => cancelTransition());
    track.addEventListener('wheel', () => cancelTransition(), {passive: true});
    track.addEventListener('keydown', event => {
      if (event.target !== track) return;
      const targets = {ArrowLeft: active - 1, ArrowRight: active + 1, Home: 0, End: slides.length - 1};
      if (event.key in targets) {event.preventDefault(); goTo(targets[event.key]);}
    });
    track.addEventListener('scroll', () => {
      if (!scheduled) {scheduled = true; requestAnimationFrame(updateGallery);}
    }, {passive: true});
    if ('ResizeObserver' in window) new ResizeObserver(updateGallery).observe(track);
    else window.addEventListener('resize', updateGallery);

    // Mobile team cards advance while visible and stop when someone starts reading.
    if (!isCase && slides.length > 1) {
      const mobileTeam = window.matchMedia('(max-width: 760px)');
      const teamMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
      const pause = document.createElement('button');
      pause.type = 'button';
      pause.className = 'team-slider-pause';
      let paused = teamMotion.matches;
      let inView = !('IntersectionObserver' in window);
      let timer;
      function scheduleTeam() {
        clearTimeout(timer);
        const running = mobileTeam.matches && !teamMotion.matches && !paused && inView && !document.hidden;
        count.setAttribute('aria-live', running ? 'off' : 'polite');
        if (running) timer = window.setTimeout(() => {
          goTo((active + 1) % slides.length, true);
          scheduleTeam();
        }, 8000);
      }
      function updateTeamPause() {
        pause.textContent = paused ? '▶' : 'Ⅱ';
        pause.setAttribute('aria-label', paused ? 'Teamleden automatisch doorschuiven starten' : 'Teamleden automatisch doorschuiven pauzeren');
        pause.setAttribute('aria-pressed', String(paused));
        scheduleTeam();
      }
      function pauseTeam() {
        paused = true;
        cancelTransition();
        updateTeamPause();
      }
      pause.addEventListener('click', () => {
        paused = !paused;
        if (paused) cancelTransition();
        updateTeamPause();
      });
      controls.insertBefore(pause, prev);
      track.addEventListener('pointerdown', pauseTeam, {passive: true});
      track.addEventListener('wheel', pauseTeam, {passive: true});
      track.addEventListener('focusin', pauseTeam);
      controls.addEventListener('click', event => {
        if (!pause.contains(event.target)) {
          paused = true;
          updateTeamPause();
        }
      });
      document.addEventListener('visibilitychange', scheduleTeam);
      mobileTeam.addEventListener('change', () => { cancelTransition(); scheduleTeam(); });
      teamMotion.addEventListener('change', () => {
        if (teamMotion.matches) pauseTeam();
        else scheduleTeam();
      });
      if ('IntersectionObserver' in window) {
        new IntersectionObserver(entries => {
          inView = entries[0].isIntersecting;
          if (!inView) cancelTransition();
          scheduleTeam();
        }, {threshold: .15}).observe(track);
      }
      updateTeamPause();
    }

    if (gallery.dataset.autoplay) {
      let timer;
      let paused = reducedMotion;
      let hovered = false;
      let inView = !('IntersectionObserver' in window);
      let visible = new Set();
      const blocked = new WeakSet();
      const pause = document.createElement('button');
      pause.type = 'button';
      pause.className = 'case-gallery-pause';
      function visibleVideos() {
        const bounds = track.getBoundingClientRect();
        return new Set(videos.filter(video => {
          const rect = video.getBoundingClientRect();
          return Math.max(0, Math.min(rect.right, bounds.right) - Math.max(rect.left, bounds.left)) > rect.width * .6;
        }));
      }
      function syncVideos() {
        const current = visibleVideos();
        videos.forEach(video => {
          const canPlay = current.has(video) && inView && !document.hidden && !paused;
          if (!canPlay) {
            video.pause();
            if (!current.has(video) && visible.has(video)) {
              if (video.readyState) video.currentTime = 0;
              blocked.delete(video);
            }
          } else if (video.paused && !video.ended && !blocked.has(video)) {
            video.play().catch(() => { blocked.add(video); schedule(); });
          }
        });
        visible = current;
      }
      function schedule(delay = Number(gallery.dataset.autoplay) || 4000) {
        clearTimeout(timer);
        syncVideos();
        const running = !paused && !hovered && inView && !document.hidden && !gallery.contains(document.activeElement);
        count.setAttribute('aria-live', running ? 'off' : 'polite');
        if (!running || track.scrollWidth <= track.clientWidth + 2) return;
        timer = window.setTimeout(() => {
          const waiting = [...visibleVideos()].some(video => !video.ended && !video.error && !blocked.has(video));
          if (waiting) { schedule(500); return; }
          const atLastPage = track.scrollLeft >= track.scrollWidth - track.clientWidth - 2;
          goTo(atLastPage ? 0 : (active + 1) % slides.length, true);
          schedule(5100);
        }, delay);
      }
      function updatePause() {
        pause.textContent = paused ? '▶' : 'Ⅱ';
        pause.setAttribute('aria-label', paused ? 'Automatisch afspelen starten' : 'Automatisch afspelen pauzeren');
        pause.setAttribute('aria-pressed', String(paused));
        schedule();
      }
      pause.addEventListener('click', () => { paused = !paused; updatePause(); });
      controls.insertBefore(pause, prev);
      videos.forEach(video => {
        video.muted = true;
        video.defaultMuted = true;
        video.playsInline = true;
        video.addEventListener('loadeddata', syncVideos);
        video.addEventListener('ended', () => schedule(0));
        video.addEventListener('error', () => { blocked.add(video); schedule(0); });
      });
      refreshPlayback = syncVideos;
      gallery.addEventListener('pointerenter', event => { if (event.pointerType === 'mouse') { hovered = true; schedule(); } });
      gallery.addEventListener('pointerleave', event => { if (event.pointerType === 'mouse') { hovered = false; schedule(); } });
      gallery.addEventListener('focusin', () => schedule());
      gallery.addEventListener('focusout', () => window.setTimeout(schedule, 0));
      document.addEventListener('visibilitychange', () => schedule());
      if ('IntersectionObserver' in window) {
        new IntersectionObserver(entries => {
          inView = entries[0].isIntersecting;
          schedule();
        }, {threshold: .2}).observe(track);
      }
      updatePause();
    }
    updateGallery();
  });

  document.querySelector('#year').textContent = new Date().getFullYear();
})();
