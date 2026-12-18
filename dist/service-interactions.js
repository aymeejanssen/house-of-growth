(() => {
  'use strict';
  document.documentElement.classList.add('service-enhanced');
  const motion = window.matchMedia('(prefers-reduced-motion: reduce)');

  function sizeViewport(viewport) {
    const width = Number(viewport.dataset.viewportWidth);
    const frame = viewport.querySelector('iframe');
    const scale = viewport.clientWidth / width;
    if (!frame || !scale) return;
    const previousScale = Number(viewport.dataset.previewScale) || scale;
    const documentHeight = Number(viewport.dataset.documentHeight);
    const position = viewport.dataset.previewPositioned ? viewport.scrollTop / previousScale : Number(viewport.dataset.initialOffset || 0);
    viewport.style.setProperty('--preview-scale', String(scale));
    viewport.dataset.previewScale = String(scale);
    frame.height = String(documentHeight || Math.ceil(viewport.clientHeight / scale));
    if (documentHeight) {
      viewport.querySelector('.portal-document').style.height = Math.ceil(documentHeight * scale) + 'px';
      viewport.scrollTop = position * scale;
      viewport.dataset.previewPositioned = 'true';
    }
  }
  const viewports = [...document.querySelectorAll('.device-viewport')];
  viewports.forEach(sizeViewport);
  if ('ResizeObserver' in window) {
    const sizes = new ResizeObserver(entries => entries.forEach(entry => sizeViewport(entry.target)));
    viewports.forEach(viewport => sizes.observe(viewport));
  } else window.addEventListener('resize', () => viewports.forEach(sizeViewport), {passive: true});

  const tree = document.querySelector('.email-tree');
  const journey = document.querySelector('.funnel-journey');
  const counter = document.querySelector('[data-response-counter]');
  const flowViewport = tree?.closest('.flow-scroll');
  let flowPositioned = false;
  function centerFlow() {
    if (flowViewport && !flowPositioned && flowViewport.scrollWidth > flowViewport.clientWidth + 4) {
      flowViewport.scrollLeft = (flowViewport.scrollWidth - flowViewport.clientWidth) / 2;
      flowPositioned = true;
    }
  }
  window.addEventListener('resize', centerFlow, {passive: true});
  let counterFrame = 0;
  let counterTimer = 0;
  function finishCounter() {
    clearTimeout(counterTimer);
    cancelAnimationFrame(counterFrame);
    if (counter) counter.textContent = counter.dataset.responseCounter;
  }
  function countResponse() {
    if (!counter) return;
    finishCounter();
    if (motion.matches) return;
    counter.textContent = '0';
    counterTimer = setTimeout(() => {
      const start = performance.now();
      const target = Number(counter.dataset.responseCounter);
      function frame(now) {
        const progress = Math.min(1, (now - start) / 1200);
        counter.textContent = String(Math.round(target * (1 - (1 - progress) ** 3)));
        if (progress < 1) counterFrame = requestAnimationFrame(frame);
      }
      counterFrame = requestAnimationFrame(frame);
    }, 100);
  }
  function play(element) {
    if (!element) return;
    if (element === tree) centerFlow();
    element.classList.remove('is-active');
    if (motion.matches) {
      element.classList.remove('motion-ready');
      element.classList.add('is-active');
      if (element === tree) finishCounter();
      return;
    }
    element.classList.add('motion-ready');
    void element.offsetWidth;
    element.classList.add('is-active');
  }
  const webSteps = [...document.querySelectorAll('.web-timeline-step')];
  const animated = [journey, tree, ...webSteps].filter(Boolean);
  if (motion.matches) animated.forEach(play);
  else if ('IntersectionObserver' in window) {
    const reveals = new IntersectionObserver(entries => entries.forEach(entry => {
      if (entry.isIntersecting) { play(entry.target); reveals.unobserve(entry.target); }
    }), {threshold: .12});
    animated.forEach(element => { element.classList.add('motion-ready'); reveals.observe(element); });
  } else animated.forEach(play);
  if (counter && !motion.matches) {
    counter.textContent = '0';
    if ('IntersectionObserver' in window) {
      const counterReveal = new IntersectionObserver(entries => entries.forEach(entry => {
        if (entry.isIntersecting) {
          countResponse();
          counterReveal.unobserve(entry.target);
        }
      }), {threshold: .15});
      counterReveal.observe(counter.closest('.funnel-lab-heading'));
    } else countResponse();
  }
  motion.addEventListener('change', () => {
    if (motion.matches) { finishCounter(); animated.forEach(play); }
  });

  if (!tree) return;
  const examples = {
    retail: {
      label: 'Retail', intro: 'Laat jouw merk opvallen in de winkel',
      introBody: 'Hi [voornaam], ik zag dat [bedrijf] [relevante winkelontwikkeling]. Onze aanpak sluit aan op de klanten die je wilt bereiken.',
      engaged: 'Van een sterk merk naar een concreet plan',
      quiet: 'Een retailcase die bij jouw plannen past',
      engagedBody: 'Hi [voornaam], voor [bedrijf] zie ik kansen rond [relevante winkelontwikkeling]. Zullen we bespreken wat daarbij past?',
      quietBody: 'Hi [voornaam], nog een andere invalshoek voor [bedrijf]: hoe bereik je de juiste klanten rond [bedrijfsontwikkeling]?'
    },
    services: {
      label: 'Dienstverlening', intro: 'Maak jouw expertise herkenbaar',
      introBody: 'Hi [voornaam], op de website van [bedrijf] las ik over [specialisatie]. Daarop sluit onze aanpak voor jouw dienstverlening aan.',
      engaged: 'Een volgende stap voor jouw dienstverlening',
      quiet: 'Vertrouwen begint bij een helder verhaal',
      engagedBody: 'Hi [voornaam], aanvullend op mijn bericht over [specialisatie]: voor [bedrijf] kunnen we samen de volgende stap concreet maken.',
      quietBody: 'Hi [voornaam], ik kom nog even terug op [bedrijf]. Hoe maken jullie [specialisatie] zichtbaar voor de klanten die daarbij passen?'
    },
    b2b: {
      label: 'B2B', intro: 'Breng jouw aanbod bij de juiste beslissers',
      introBody: 'Hi [voornaam], ik zag dat [bedrijf] actief is in [niche] en werkt aan [bedrijfsontwikkeling]. Daar zie ik een relevante aansluiting.',
      engaged: 'Van eerste interesse naar een passend gesprek',
      quiet: 'Een relevante case voor jouw organisatie',
      engagedBody: 'Hi [voornaam], naar aanleiding van [bedrijfsontwikkeling] bij [bedrijf] heb ik een concrete aanpak voor jullie niche. Tijd om die te bespreken?',
      quietBody: 'Hi [voornaam], een korte aanvulling voor [bedrijf]: rond [bedrijfsontwikkeling] kunnen juist de juiste beslissers het verschil maken.'
    }
  };
  let industry = 'retail';
  let interaction = 'engaged';
  function updateFlow() {
    const sample = examples[industry];
    tree.querySelector('[data-intro-subject]').textContent = sample.intro;
    tree.querySelector('[data-intro-body]').textContent = sample.introBody;
    tree.querySelector('[data-flow-context]').textContent = sample.label;
    tree.querySelector('[data-engaged-subject]').textContent = sample.engaged;
    tree.querySelector('[data-quiet-subject]').textContent = sample.quiet;
    tree.querySelector('[data-engaged-body]').textContent = sample.engagedBody.replace('{goal}', 'jouw volgende stap');
    tree.querySelector('[data-quiet-body]').textContent = sample.quietBody.replace('{goal}', 'jouw volgende stap');
    tree.querySelectorAll('[data-industry]').forEach(button => button.setAttribute('aria-pressed', String(button.dataset.industry === industry)));
    tree.querySelectorAll('[data-route]').forEach(path => path.classList.toggle('is-selected', path.dataset.route === industry));
    tree.querySelectorAll('[data-choice]').forEach(button => button.setAttribute('aria-pressed', String(button.dataset.choice === interaction)));
    tree.querySelectorAll('[data-interaction]').forEach(path => path.classList.toggle('is-selected', path.dataset.interaction === interaction));
    tree.querySelectorAll('[data-leaf]').forEach(leaf => leaf.classList.toggle('is-selected', leaf.dataset.leaf === interaction));
  }
  tree.querySelectorAll('[data-industry]').forEach(button => button.addEventListener('click', () => {
    industry = button.dataset.industry;
    updateFlow();
    play(tree);
  }));
  tree.querySelectorAll('[data-choice]').forEach(button => button.addEventListener('click', () => {
    interaction = button.dataset.choice;
    updateFlow();
  }));
  updateFlow();
})();
