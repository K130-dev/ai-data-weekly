// A downloaded preview has no HTTP server to resolve directory URLs.
if (location.protocol === 'file:') {
  for (const link of document.querySelectorAll('a[href]')) {
    if (link.protocol === 'file:' && link.pathname.endsWith('/')) {
      link.pathname += 'index.html';
    }
  }
}

for (const button of document.querySelectorAll('[data-copy]')) {
  if (location.protocol === 'file:') continue;
  button.hidden = false;
  const label = button.querySelector('span');
  const initial = label.textContent;
  let timer;
  button.addEventListener('click', async () => {
    const url = new URL(button.dataset.copy, document.baseURI).href;
    try {
      await navigator.clipboard.writeText(url);
      label.textContent = '已复制';
      clearTimeout(timer);
      timer = setTimeout(() => { label.textContent = initial; }, 2200);
    } catch {
      window.prompt('复制本期链接', url);
    }
  });
}

const filters = document.querySelector('.archive-filter');
if (filters?.querySelector('[data-filter]')) {
  const modes = filters.querySelectorAll('[data-mode]');
  const options = [...filters.querySelectorAll('[data-filter]')];
  const count = document.querySelector('.archive-count');
  filters.hidden = false;

  function show(mode, option) {
    for (const tab of modes) {
      const active = tab.dataset.mode === mode;
      if (tab.dataset.mode === 'all') {
        tab.setAttribute('aria-pressed', active);
      } else {
        const panel = document.getElementById(tab.dataset.mode);
        tab.hidden = !panel.childElementCount;
        tab.setAttribute('aria-expanded', active);
        panel.hidden = !active;
      }
    }
    for (const tag of options) tag.setAttribute('aria-pressed', tag === option);

    const selected = option ? JSON.parse(option.dataset.filter) : [];
    let issues = 0;
    let articles = 0;
    for (const row of document.querySelectorAll('.year .issue-row')) {
      const stories = [...row.querySelectorAll('[data-companies]')];
      for (const story of stories) {
        story.hidden = selected.length > 0 &&
          !JSON.parse(story.dataset[mode]).some(tag => selected.includes(tag));
      }
      const visible = stories.filter(story => !story.hidden);
      row.hidden = !visible.length;
      if (visible.length) issues++;
      articles += visible.length;
      // Keep relative URLs intact and direct the whole row to a lone match.
      const hash = visible.length === 1 ? visible[0].hash : '';
      for (const link of row.querySelectorAll('.thumbnail, .date, .open')) {
        if (link.hash !== hash) {
          link.setAttribute('href', link.getAttribute('href').split('#')[0] + hash);
        }
      }
    }
    for (const year of document.querySelectorAll('.year')) {
      year.hidden = !year.querySelector('.issue-row:not([hidden])');
    }
    count.textContent = `${issues} 期 · ${articles} 篇`;
  }

  // Back restores this archive entry. A fresh visit starts with the complete index.
  const saved = history.state?.archiveFilter;
  const restored = saved && options.find(tag =>
    tag.dataset.field === saved.mode && tag.textContent === saved.label);
  show(saved?.mode || 'all', restored);
  if (restored) {
    const panel = restored.closest('.filter-panel');
    panel.scrollTop = restored.getBoundingClientRect().top - panel.getBoundingClientRect().top - panel.clientHeight / 2;
  }

  filters.addEventListener('click', event => {
    const button = event.target.closest('button');
    if (!button) return;
    const mode = button.getAttribute('aria-expanded') === 'true' ? 'all' :
      button.dataset.mode || button.dataset.field;
    const option = button.dataset.field && button.getAttribute('aria-pressed') !== 'true' ? button : null;
    show(mode, option);
    history.replaceState({ ...history.state, archiveFilter: { mode, label: option?.textContent } }, '');
  });
}
