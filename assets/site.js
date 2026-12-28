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
