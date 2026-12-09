(() => {
  const body = document.body;
  const nav = document.getElementById('sideNav');
  const links = [...document.querySelectorAll('.nav-link')];
  const sections = [...document.querySelectorAll('.doc-section')];
  const toc = document.getElementById('tocLinks');
  const crumb = document.getElementById('crumbCurrent');
  const toast = document.getElementById('toast');
  let toastTimer;

  function showToast(message) {
    toast.textContent = message;
    toast.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toast.classList.remove('show'), 1700);
  }

  // Build a contextual table of contents from the active article.
  function buildToc(section) {
    toc.innerHTML = '';
    if (!section) return;
    const headings = [...section.querySelectorAll('h2, h3')];
    headings.forEach((heading, index) => {
      if (!heading.id) heading.id = `${section.id}-heading-${index}`;
      const a = document.createElement('a');
      a.href = `#${heading.id}`;
      a.className = 'toc-link';
      a.textContent = heading.textContent;
      if (heading.tagName === 'H3') a.style.paddingLeft = '20px';
      toc.appendChild(a);
    });
  }

  function activate(id) {
    const section = document.getElementById(id);
    if (!section) return;
    links.forEach(link => link.classList.toggle('active', link.dataset.nav === id));
    crumb.textContent = section.dataset.title || section.querySelector('h1')?.textContent || 'Documentation';
    buildToc(section);
  }

  links.forEach(link => link.addEventListener('click', () => {
    activate(link.dataset.nav);
    body.classList.remove('nav-open');
  }));

  const observer = new IntersectionObserver(entries => {
    const visible = entries.filter(entry => entry.isIntersecting).sort((a,b) => b.intersectionRatio - a.intersectionRatio)[0];
    if (visible) activate(visible.target.id);
  }, { rootMargin: '-15% 0px -70% 0px', threshold: [0, .1, .25, .5] });
  sections.forEach(section => observer.observe(section));

  document.getElementById('navSearch').addEventListener('input', event => {
    const query = event.target.value.trim().toLowerCase();
    links.forEach(link => {
      const match = link.textContent.toLowerCase().includes(query);
      link.style.display = match ? 'flex' : 'none';
    });
  });

  document.getElementById('mobileMenu').addEventListener('click', () => body.classList.toggle('nav-open'));
  document.getElementById('themeToggle').addEventListener('click', () => body.classList.toggle('dark'));

  async function copyText(text) {
    try {
      await navigator.clipboard.writeText(text);
      showToast('已复制到剪贴板');
    } catch (error) {
      const area = document.createElement('textarea');
      area.value = text;
      document.body.appendChild(area);
      area.select();
      document.execCommand('copy');
      area.remove();
      showToast('已复制到剪贴板');
    }
  }

  document.addEventListener('click', event => {
    const button = event.target.closest('[data-copy], [data-copy-text]');
    if (!button) return;
    const targetId = button.dataset.copy;
    const text = targetId ? document.getElementById(targetId)?.innerText : button.dataset.copyText;
    if (text) copyText(text);
  });

  const initial = location.hash.replace('#','');
  if (initial && document.getElementById(initial)) {
    activate(initial);
  } else {
    activate('overview');
  }
})();
