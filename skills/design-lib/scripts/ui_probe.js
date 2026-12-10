// Rendered-page probe for design-lib core rules. Paste the whole expression into the browser
// (playwright_evaluate, javascript_tool, or devtools). Returns a JSON-able report.
// Checks: interactive hit area >= 40x40, text contrast (WCAG AA), horizontal overflow,
// accessible names on buttons/links/inputs. Limits: contrast ignores background images and
// gradients (those elements are listed as "unknown"); hit-area overlap between neighbours is
// not computed.
(() => {
  const vis = e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && s.opacity !== '0'; };
  const label = e => (e.id ? '#' + e.id : e.tagName.toLowerCase()) + (e.className && typeof e.className === 'string' ? '.' + e.className.trim().split(/\s+/)[0] : '') +
    ' "' + (e.getAttribute('aria-label') || e.textContent || '').trim().slice(0, 24) + '"';
  const parse = c => { const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return null; const p = m[1].split(/[ ,\/]+/).map(Number); return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 }; };
  const lum = ({ r, g, b }) => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b); };
  const bgOf = e => { let n = e; while (n) { const s = getComputedStyle(n);
      if (s.backgroundImage !== 'none') return 'unknown';
      const c = parse(s.backgroundColor); if (c && c.a > 0.99) return c; n = n.parentElement; } return { r: 255, g: 255, b: 255, a: 1 }; };

  const out = { hitArea: [], contrast: [], unknownContrast: 0, noName: [], overflowX: false };
  document.querySelectorAll('a[href],button,input:not([type=hidden]),select,textarea,[role=button],[tabindex]:not([tabindex="-1"])').forEach(e => {
    if (!vis(e)) return;
    const r = e.getBoundingClientRect();
    if (r.width < 40 || r.height < 40) out.hitArea.push(label(e) + ' ' + Math.round(r.width) + 'x' + Math.round(r.height));
    const name = (e.getAttribute('aria-label') || e.getAttribute('aria-labelledby') || e.textContent || e.value || e.getAttribute('title') || '').trim();
    const labelled = e.labels && e.labels.length;
    if (!name && !labelled) out.noName.push(label(e));
  });
  const seen = new Set();
  document.querySelectorAll('body *').forEach(e => {
    if (!vis(e)) return;
    const own = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
    if (!own) return;
    const s = getComputedStyle(e), fg = parse(s.color), bg = bgOf(e);
    if (!fg) return;
    if (bg === 'unknown') { out.unknownContrast++; return; }
    const a = fg.a < 1 ? { r: fg.r * fg.a + bg.r * (1 - fg.a), g: fg.g * fg.a + bg.g * (1 - fg.a), b: fg.b * fg.a + bg.b * (1 - fg.a) } : fg;
    const L1 = lum(a), L2 = lum(bg), ratio = (Math.max(L1, L2) + 0.05) / (Math.min(L1, L2) + 0.05);
    const size = parseFloat(s.fontSize), bold = parseInt(s.fontWeight) >= 700;
    const need = (size >= 24 || (size >= 18.66 && bold)) ? 3 : 4.5;
    const key = label(e) + ratio.toFixed(2);
    if (ratio < need && !seen.has(key)) { seen.add(key); out.contrast.push(label(e) + ' ' + ratio.toFixed(2) + ':1 needs ' + need); }
  });
  out.overflowX = document.documentElement.scrollWidth > window.innerWidth + 1;
  out.summary = { hitAreaFails: out.hitArea.length, contrastFails: out.contrast.length, noName: out.noName.length, overflowX: out.overflowX, contrastUnknown: out.unknownContrast };
  return out;
})()
