(() => {
  const dialog = document.querySelector('#viewer');
  if (!dialog.showModal) return;

  const stage = dialog.querySelector('.stage');
  const image = stage.querySelector('img');
  const original = dialog.querySelector('#original');
  const larger = dialog.querySelector('#larger');
  const smaller = dialog.querySelector('#smaller');
  const ratio = dialog.querySelector('#ratio');
  const pointers = new Map();
  let minimum, scale, width, height, tap, lastTap, opener;
  const maximum = 3;

  function point(event) {
    const rect = stage.getBoundingClientRect();
    return { x: event.clientX - rect.left, y: event.clientY - rect.top };
  }

  function center() {
    return { x: stage.clientWidth / 2, y: stage.clientHeight / 2 };
  }

  // Use the position within the original page to keep the same detail under the pointer.
  function zoom(next, from = center(), to = from) {
    const x = (from.x + stage.scrollLeft - Math.max(0, (stage.clientWidth - width * scale) / 2)) / scale;
    const y = (from.y + stage.scrollTop - Math.max(0, (stage.clientHeight - height * scale) / 2)) / scale;
    scale = Math.min(maximum, Math.max(minimum, next));
    image.style.width = width * scale + 'px';
    stage.scrollTo(x * scale - to.x, y * scale - to.y);
    smaller.disabled = scale <= minimum;
    larger.disabled = scale >= maximum;
    ratio.textContent = Math.round(scale * 100) + '%';
  }

  function fit() {
    minimum = Math.min(1, stage.clientWidth / width);
    zoom(minimum);
  }

  for (const link of document.querySelectorAll('[data-zoom]')) {
    link.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      opener = link;
      const source = link.querySelector('img') || link.closest('article').querySelector('img');
      width = source.naturalWidth || Number(source.getAttribute('width'));
      height = source.naturalHeight || Number(source.getAttribute('height'));
      original.href = image.src = link.href;
      image.alt = source.alt;
      image.style.aspectRatio = width + '/' + height;
      dialog.showModal();
      scale = 1;
      fit();
      // A narrow screen needs a larger view even when the original is already at page width.
      const initial = Math.min(1, Math.max(minimum, 820 / width));
      zoom(initial);
      stage.scrollTo(0, 0);
      if (event.target === source && event.detail && initial > minimum) {
        const box = source.getBoundingClientRect();
        const anchor = center();
        stage.scrollTo(event.offsetX * width * scale / box.width - anchor.x,
                       event.offsetY * height * scale / box.height - anchor.y);
      }
      if (location.protocol !== 'file:') {
        history.pushState({ viewer: true }, '', location.href);
      }
    });
  }

  function close() {
    dialog.close();
    if (history.state?.viewer) history.back();
  }
  dialog.querySelector('#close').onclick = close;
  dialog.addEventListener('cancel', e => { e.preventDefault(); close(); });
  dialog.addEventListener('close', () => {
    pointers.clear();
    tap = lastTap = null;
    opener.focus({ preventScroll: true });
  });
  window.addEventListener('popstate', () => {
    if (dialog.open) dialog.close();
  });
  window.addEventListener('resize', () => { if (dialog.open) fit(); });

  larger.onclick = () => zoom(scale * 1.3);
  smaller.onclick = () => zoom(scale / 1.3);
  ratio.onclick = fit;
  dialog.addEventListener('keydown', event => {
    if (event.ctrlKey || event.metaKey || event.altKey) return;
    const actions = {
      '+': larger.onclick, '=': larger.onclick, '-': smaller.onclick, '0': fit,
      ArrowUp: () => stage.scrollBy(0, -72), ArrowDown: () => stage.scrollBy(0, 72),
      ArrowLeft: () => stage.scrollBy(-72, 0), ArrowRight: () => stage.scrollBy(72, 0),
    };
    if (Object.hasOwn(actions, event.key)) {
      event.preventDefault();
      actions[event.key]();
    }
  });
  stage.addEventListener('wheel', event => {
    if (event.ctrlKey || event.metaKey) {
      event.preventDefault();
      zoom(scale * Math.exp(-event.deltaY * .006), point(event));
    }
  }, { passive: false });

  const distance = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);
  function gesture() {
    const [a, b] = pointers.values();
    if (!b) return { at: a, span: 1 };
    return { at: { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 }, span: Math.max(1, distance(a, b)) };
  }

  stage.addEventListener('pointerdown', event => {
    if (event.button !== 0 || pointers.size >= 2) return;
    stage.setPointerCapture(event.pointerId);
    pointers.set(event.pointerId, point(event));
    tap = pointers.size === 1 ? point(event) : null;
  });
  stage.addEventListener('pointermove', event => {
    if (!pointers.has(event.pointerId)) return;
    const before = gesture();
    const current = point(event);
    if (tap && distance(tap, current) > 5) tap = null;
    pointers.set(event.pointerId, current);
    const after = gesture();
    zoom(scale * after.span / before.span, before.at, after.at);
  });
  stage.addEventListener('pointerup', event => {
    if (!pointers.delete(event.pointerId) || !tap) return;
    if (lastTap && event.timeStamp - lastTap.time < 350 && distance(lastTap, tap) < 32) {
      zoom(scale >= 1.5 ? minimum : Math.max(1, scale * 2), tap);
      lastTap = null;
    } else {
      lastTap = { ...tap, time: event.timeStamp };
    }
  });
  stage.addEventListener('lostpointercapture', event => pointers.delete(event.pointerId));
})();
