/* Interface geral: botão "voltar ao topo" e link ativo do menu */
(() => {
  'use strict';
  const toTop = document.querySelector('.fab--up');
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');

  // Ano atual no rodapé
  document.querySelectorAll('[data-year]').forEach(el => { el.textContent = new Date().getFullYear(); });

  // Marca no menu a seção na tela ou a página atual
  const links = [...document.querySelectorAll('[data-nav]')];
  const normalizePath = p => (p.endsWith('/') ? p : `${p}/`).replace(/\/index\.html\/$/, '/');
  const currentPath = normalizePath(location.pathname);
  const pageLink = links.find(a => {
    const href = a.getAttribute('href');
    return href && href.startsWith('/') && normalizePath(href) === currentPath;
  });
  const sections = links
    .filter(a => a.getAttribute('href')?.startsWith('#'))
    .map(a => ({ a, el: document.getElementById(a.getAttribute('href').slice(1)) }))
    .filter(s => s.el);
  const setActive = () => {
    const mark = window.scrollY + window.innerHeight * 0.35;
    let current = null;
    sections.forEach(s => {
      // "Início" aponta para o topo; as demais usam a posição da seção
      const top = s.el.classList.contains('site-header') ? 0 : s.el.getBoundingClientRect().top + window.scrollY;
      if (top <= mark) current = s;
    });
    links.forEach(l => l.removeAttribute('aria-current'));
    if (current) current.a.setAttribute('aria-current', 'true');
    else if (pageLink) pageLink.setAttribute('aria-current', 'page');
  };

  // Botão de topo e item ativo do menu: no máximo um cálculo por quadro de animação
  let ticking = false;
  const onViewportChange = () => {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(() => {
      if (toTop) toTop.hidden = window.scrollY < 700;
      setActive();
      ticking = false;
    });
  };
  window.addEventListener('scroll', onViewportChange, { passive: true });
  window.addEventListener('resize', onViewportChange, { passive: true });
  onViewportChange();
  setActive();

  toTop?.addEventListener('click', () => {
    window.scrollTo({ top: 0, behavior: reduceMotion.matches ? 'auto' : 'smooth' });
  });

  // Logo (cabeçalho e rodapé) e item "Início": sempre voltam ao topo da página.
  // O link nativo #inicio não funciona direito porque o alvo é o próprio cabeçalho fixo.
  document.querySelectorAll('a[href="#inicio"]').forEach(a => {
    a.addEventListener('click', e => {
      e.preventDefault();
      window.scrollTo({ top: 0, behavior: reduceMotion.matches ? 'auto' : 'smooth' });
      history.replaceState(null, '', location.pathname + location.search);
    });
  });
})();
