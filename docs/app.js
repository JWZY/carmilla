'use strict';

// Retired research routes land on the relevant surviving page. Saved tier
// rankings remain untouched: this site no longer reads or writes localStorage.
const pages = [...document.querySelectorAll('.page')];
const navigation = [...document.querySelectorAll('nav [data-page]')];
const aliases = {
  builds: 'design-rubric',
  direction: 'design-rubric',
  connections: 'design-rubric',
  feedback: 'design-rubric',
  inventory: 'review',
  'talent-map': 'review',
  'base-kits': 'review',
  'carmilla-tiers': 'review',
};
let currentPage;

function route({ focus = false } = {}) {
  const hash = location.hash.slice(1);
  if (hash === 'main') {
    document.getElementById('main').focus();
    if (currentPage) return;
  }
  const id = pages.some(page => page.id === hash) ? hash : (Object.hasOwn(aliases, hash) ? aliases[hash] : 'review');
  if (hash !== id && hash !== 'main') history.replaceState(null, '', `#${id}`);
  for (const page of pages) page.hidden = page.id !== id;
  for (const link of navigation) {
    if (link.dataset.page === id) link.setAttribute('aria-current', 'page');
    else link.removeAttribute('aria-current');
  }
  const heading = document.querySelector(`#${id} h1`);
  document.title = `Carmilla — ${heading.textContent}`;
  if (focus && currentPage !== id) {
    heading.focus({ preventScroll: true });
    window.scrollTo({ top: 0, behavior: 'instant' });
  }
  currentPage = id;
}

window.addEventListener('hashchange', () => route({ focus: true }));
route();
