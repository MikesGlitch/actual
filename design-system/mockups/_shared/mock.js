// Mockup-only helper: theme switcher and dark twins. No framework, no data.
(() => {
  const root = document.documentElement;
  const themes = ['light', 'dark', 'midnight'];
  function set(theme) {
    root.setAttribute('data-theme', theme);
    document.querySelectorAll('[data-set-theme]').forEach(b => {
      b.classList.toggle('is-on', b.getAttribute('data-set-theme') === theme);
      b.setAttribute('aria-pressed', b.getAttribute('data-set-theme') === theme);
    });
    try { history.replaceState(null, '', '#' + theme); } catch (e) {}
  }
  document.querySelectorAll('[data-set-theme]').forEach(b => {
    b.addEventListener('click', () => set(b.getAttribute('data-set-theme')));
  });
  // A frame marked data-twin="dark" gets a fixed dark copy next to it, so
  // light and dark can be compared without touching the switcher.
  document.querySelectorAll('[data-twin]').forEach(el => {
    const theme = el.getAttribute('data-twin');
    const copy = el.cloneNode(true);
    copy.removeAttribute('data-twin');
    copy.removeAttribute('id');
    copy.setAttribute('data-theme', theme);
    copy.classList.add('themed');
    const wrap = document.createElement('div');
    wrap.className = 'twin';
    const label = document.createElement('div');
    label.className = 'twin-label';
    label.textContent = 'Same screen, ' + theme + ' theme (fixed; not affected by the switcher)';
    wrap.appendChild(label);
    wrap.appendChild(copy);
    if (el.parentNode.classList.contains('frame-item')) {
      const fig = el.parentNode.cloneNode(false);
      const cap = document.createElement('figcaption');
      cap.innerHTML = '<b>' + theme.charAt(0).toUpperCase() + theme.slice(1) + '</b> theme, same state';
      fig.appendChild(cap);
      fig.appendChild(copy);
      el.parentNode.after(fig);
    } else {
      el.after(wrap);
    }
  });
  const wanted = (location.hash || '').slice(1);
  set(themes.indexOf(wanted) >= 0 ? wanted : 'light');
})();
