/* Tap-to-explain for Samachar Pathshala.
   Wraps known terms (glossary.json) and Article numbers in the page so that
   hovering shows a one-line meaning and tapping opens a side panel with the full explanation.
   Used by the daily page (index.html) and by every topic note (data-auto). */
(function () {
  const me = document.currentScript;
  const here = me.src.replace(/[^/]*$/, '');
  const auto = me.dataset.auto !== undefined;
  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const css = `
.g{border-bottom:1.5px dotted #1d2bd8;cursor:help;position:relative}
@media(hover:hover){.g:hover::after{content:attr(data-tip);position:absolute;left:0;top:1.55em;z-index:50;width:max-content;max-width:290px;background:#111;color:#fff;font:400 12.5px/1.45 Inter,system-ui,sans-serif;padding:7px 10px;border-radius:6px;white-space:normal;text-transform:none;letter-spacing:0;box-shadow:0 4px 14px rgba(0,0,0,.25)}}
.fy{font:600 12px/1.3 Inter,system-ui,sans-serif;color:#7a3300;background:#fff1e3;border:1px solid #efc59c;border-radius:5px;padding:4px 9px;margin:6px 0 0 14px;cursor:pointer}.fy:hover{background:#ffe4c8}@media print{.fy{display:none}}.mo{display:inline-block;font:600 12.5px/1 Inter,system-ui,sans-serif;color:#1d2bd8;background:none;border:0;border-bottom:1px solid #1d2bd8;padding:0 0 2px;margin:8px 0 2px;cursor:pointer}
#gp[hidden]{display:none}
#gp .gb{position:fixed;inset:0;background:rgba(0,0,0,.28);z-index:90}
#gp aside{position:fixed;top:0;right:0;bottom:0;width:min(500px,96vw);background:#fff;color:#111;z-index:91;overflow:auto;padding:22px 22px 30px;box-shadow:-10px 0 34px rgba(0,0,0,.2);font:400 15px/1.55 Inter,system-ui,sans-serif}
#gp h4{font:700 20px/1.25 Georgia,serif;margin:0 34px 2px 0}
#gp .gf{color:#555;margin:0 0 12px;font-size:14px}
#gp h5{font:700 12px/1.4 Inter,system-ui,sans-serif;text-transform:uppercase;letter-spacing:.07em;color:#555;margin:18px 0 6px}
#gp p{margin:0 0 9px}#gp ul{margin:0 0 9px;padding-left:19px}#gp li{margin:3px 0}
#gp .gx{position:absolute;top:12px;right:12px;width:34px;height:34px;border:0;border-radius:50%;background:#eee;font-size:20px;line-height:1;cursor:pointer}
#gp .gl{display:inline-block;margin-top:10px;font-weight:600;color:#1d2bd8}
#gp .gk{margin-top:14px;font-size:13px;color:#555}
@media(max-width:700px){#gp aside{top:auto;left:0;width:auto;max-height:76vh;border-radius:16px 16px 0 0;box-shadow:0 -10px 34px rgba(0,0,0,.25)}}
button.pq{font:500 11px/1.2 Inter,system-ui,sans-serif;color:#1d2bd8;background:none;border:0;border-bottom:1.5px dotted #1d2bd8;padding:0 0 1px;cursor:pointer}
#gp .qb+.qb{border-top:1px solid #ddd;margin-top:18px;padding-top:4px}
#gp .qo{list-style:none;padding:0;margin:8px 0}#gp .qo li{padding:6px 9px;border:1px solid #e3e3e3;border-radius:6px;margin:5px 0}
#gp .qo li{padding:0;overflow:hidden}#gp .qo button{width:100%;text-align:left;font:inherit;color:inherit;background:none;border:0;padding:8px 10px;cursor:pointer}
#gp .qo button:hover:enabled{background:#f1f3ff}#gp .qo button:focus-visible{outline:2px solid #1d2bd8;outline-offset:-2px}#gp .qo button:disabled{cursor:default}
#gp .qo li.ok{background:#e4f5e9;border-color:#58a36c;font-weight:600}#gp .qo li.no{background:#fdeaea;border-color:#cf6a6a}
#gp .qs{font:500 13px/1.3 Inter,system-ui,sans-serif;color:#1d2bd8;background:none;border:0;border-bottom:1px solid #1d2bd8;padding:0 0 1px;cursor:pointer}
#gp .qr:focus{outline:none}#gp .qr b.y{color:#1d6b35}#gp .qr b.x{color:#a32626}
#gp .qi{font-weight:500;margin:0 0 10px}#gp .ql{list-style:none;padding:0;margin:0 0 12px;border-top:1px solid #e6e6e0}
#gp .ql li{display:grid;grid-template-columns:2.1em 1fr;margin:0;padding:8px 0;border-bottom:1px solid #e6e6e0}#gp .ql b{color:#555;font-weight:600}
#gp .qz{font-weight:600;margin:12px 0 10px}
#gp .tw{overflow-x:auto;margin:0 0 12px}#gp .qt{border-collapse:collapse;width:100%;font-size:14.5px;line-height:1.45}
#gp .qt th,#gp .qt td{border:1px solid #dcdcd4;padding:7px 9px;text-align:left;vertical-align:top}#gp .qt th{background:#f3f3ee;font-weight:600;font-size:13px}#gp .qt .n{width:1%;white-space:nowrap;color:#555;font-weight:600}
#gp .qm{display:grid;grid-template-columns:1fr 1fr;gap:0 14px;margin:0 0 12px}#gp .qm>div{display:grid;grid-template-rows:subgrid;grid-row:span 2}#gp .qm .ql{margin:0}#gp .qm h6{font:600 13px/1.4 Inter,system-ui,sans-serif;margin:0 0 6px;color:#333}#gp .qm h6 span{display:block;font-weight:400;color:#555}
#gp .qm.long{grid-template-columns:1fr}#gp .qm.long>div{display:block}#gp .qm.long .ql{margin-bottom:12px}
#gp .qo .cd{display:inline-grid;grid-template-columns:repeat(var(--c),3.6em)}
#gp .qo button{display:grid;grid-template-columns:2em 1fr}
#gp .qa{margin-top:10px}#gp .qw{color:#333;background:#f6f6f2;padding:8px 10px;border-radius:6px}
@media print{.g{border:0}button.pq{border:0;color:inherit}.mo,#gp{display:none!important}}`;
  document.head.appendChild(Object.assign(document.createElement('style'), { textContent: css }));

  let G = {}, ALIAS = {}, RX = null, RT = null;
  const seenBy = new WeakMap();
  const ART = 'Art(?:icles?|\\.)\\s?\\d+[A-Z]?(?:\\(\\d+[A-Za-z]?\\))*';
  const rxEsc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

  const ready = fetch(here + 'glossary.json').then(r => r.json()).then(j => {
    G = j;
    const names = [];
    for (const k in G) { if (k.startsWith('Article ')) continue; names.push(k); (G[k].a || []).forEach(a => { ALIAS[a] = k; names.push(a); }); }
    names.sort((a, b) => b.length - a.length);
    const body = '(^|[^A-Za-z0-9])(' + ART + '|20[12]\\d Q\\d{1,3}|' + names.map(rxEsc).join('|') + ')(?![A-Za-z0-9])';
    RX = new RegExp(body, 'g'); RT = new RegExp(body);
  }).catch(() => { });

  function keyOf(term) {
    if (/^Art/.test(term)) {
      const n = (term.match(/\d+[A-Z]?(?:\(\d+[A-Za-z]?\))*/) || [''])[0];
      if (G['Article ' + n]) return 'Article ' + n;
      const base = n.replace(/\(.*$/, '');
      return G['Article ' + base] ? 'Article ' + base : null;
    }
    if (G[term]) return term;
    return ALIAS[term] || null;
  }
  const tip = k => { const d = G[k]; const first = String(d.t).split('\n')[0]; return (d.f ? d.f + '. ' : '') + (first.length > 150 ? first.slice(0, 147) + '…' : first); };

  function apply(root) {
    if (!RX || !root) return;
    const skip = '.qb:not(.done),.kw,.g,a,button,script,style,summary,h1,h2,h3,.tag,.pq,nav,header,#gp h4';
    const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
      acceptNode: n => (!n.parentElement || n.parentElement.closest(skip) || !RT.test(n.nodeValue)) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT
    });
    const nodes = []; while (w.nextNode()) nodes.push(w.currentNode);
    for (const n of nodes) {
      const box = n.parentElement.closest('.it,details,.box,.gt,section,article') || root;
      let seen = seenBy.get(box); if (!seen) { seen = new Set(); seenBy.set(box, seen); }
      const s = n.nodeValue, out = document.createDocumentFragment(); let last = 0, m, did = false; RX.lastIndex = 0;
      while ((m = RX.exec(s))) {
        const term = m[2], start = m.index + m[1].length, ref = /^20\d\d Q\d+$/.test(term), k = ref ? null : keyOf(term);
        if (!ref && (!k || seen.has(k))) continue;
        if (k) seen.add(k);
        out.append(s.slice(last, start));
        const sp = document.createElement('span');
        sp.className = 'g'; sp.tabIndex = 0; sp.textContent = term;
        if (ref) { sp.dataset.q = term.replace(' Q', '-'); sp.dataset.tip = 'Try this question'; }
        else { sp.dataset.g = k; sp.dataset.tip = tip(k); }
        out.append(sp); last = start + term.length; did = true;
      }
      if (did) { out.append(s.slice(last)); n.replaceWith(out); }
    }
  }

  // "## heading", "- bullet", plain paragraph; **bold**
  function fmt(lines) {
    const b = s => esc(s).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>');
    let h = '', ul = false;
    for (const s of (Array.isArray(lines) ? lines : String(lines || '').split('\n'))) {
      if (s.startsWith('- ')) { if (!ul) { h += '<ul>'; ul = true; } h += '<li>' + b(s.slice(2)) + '</li>'; continue; }
      if (ul) { h += '</ul>'; ul = false; }
      h += s.startsWith('## ') ? '<h5>' + b(s.slice(3)) + '</h5>' : '<p>' + b(s) + '</p>';
    }
    return h + (ul ? '</ul>' : '');
  }

  let panel;
  function open(o) {
    if (!panel) {
      panel = document.createElement('div'); panel.id = 'gp'; panel.hidden = true;
      panel.innerHTML = '<div class="gb"></div><aside role="dialog" aria-modal="true"><button class="gx" aria-label="Close">×</button><h4></h4><p class="gf"></p><div class="gt"></div><a class="gl" hidden></a></aside>';
      document.body.appendChild(panel);
      panel.querySelector('.gb').onclick = close; panel.querySelector('.gx').onclick = close;
    }
    panel.querySelector('h4').textContent = o.title || '';
    const f = panel.querySelector('.gf'); f.textContent = o.sub || ''; f.hidden = !o.sub;
    const t = panel.querySelector('.gt'); t.innerHTML = o.html || ''; seenBy.delete(t);
    const l = panel.querySelector('.gl'); l.hidden = !o.link; if (o.link) { l.href = o.link; l.textContent = o.linkText || 'Open the full topic note'; }
    panel.hidden = false; panel.querySelector('aside').scrollTop = 0;
    const self = new Set([o.key]); seenBy.set(t, self); apply(t);
  }
  function close() { if (panel) panel.hidden = true; }
  function openTerm(k) { const d = G[k]; if (!d) return; open({ key: k, title: k, sub: d.f, html: fmt(d.t), link: d.n ? here + '../notes/' + d.n : null }); }

  // Past questions: docs/pyq/<year>.json, built by tools/build_pyq.py
  const yearCache = {};
  const year = y => yearCache[y] || (yearCache[y] = fetch(here + '../pyq/' + y + '.json').then(r => r.json()).catch(() => ({})));
  // The reader chooses an option first. Only then are the answer and the reason shown.
  // Reasons: the card's own `why`, else docs/pyq/why.json.
  const L = 'abcd';
  let whyAll = null;
  const loadWhy = () => whyAll || (whyAll = fetch(here + '../pyq/why.json').then(r => r.json()).catch(() => { whyAll = null; return {}; }));
  // Question stem -> readable blocks: intro, numbered statements, tables for pairs and rows, two lists for "Match List I".
  const NUM = /^(\d{1,2}|[IVX]+|[A-E])\. (.*)$/;
  function stem(s) {
    const it = a => '<ul class="ql">' + a.map(([n, t]) => '<li><b>' + esc(n) + '.</b><span>' + esc(t) + '</span></li>').join('') + '</ul>';
    const table = (head, rows) => '<div class="tw"><table class="qt">' + (head ? '<tr>' + head.map(x => '<th>' + esc(x) + '</th>').join('') + '</tr>' : '') +
      rows.map(r => '<tr>' + r.map((x, i) => '<td' + (i ? '' : ' class="n"') + '>' + esc(x) + '</td>').join('') + '</tr>').join('') + '</table></div>';
    const take = (i, test) => { const a = []; while (i < s.length && test(s[i])) a.push(s[i++]); return a; };
    const isPair = s.some(x => !NUM.test(x) && /\bpairs?\b|\brows\b/i.test(x));
    let h = '', intro = '';
    const flush = () => { if (intro) h += '<p class="qi">' + esc(intro) + '</p>'; intro = ''; };
    for (let i = 0; i < s.length;) {
      const x = s[i];
      if (/^List I \(/.test(x)) {
        flush(); const A = take(i + 1, l => NUM.test(l)), t2 = s[i + 1 + A.length] || '', B = take(i + 2 + A.length, l => NUM.test(l));
        const col = (t, a) => { const m = t.match(/^(List I+) \((.*)\)$/) || [0, t, '']; return '<div><h6>' + esc(m[1]) + '<span>' + esc(m[2]) + '</span></h6>' + it(a.map(l => l.match(NUM).slice(1))) + '</div>'; };
        h += '<div class="qm' + (A.concat(B).some(l => l.length > 60) ? ' long' : '') + '">' + col(x, A) + col(t2, B) + '</div>'; i += 2 + A.length + B.length; continue;
      }
      if (x[0] === '|') {
        flush(); const R = take(i, l => l[0] === '|').map(l => l.slice(1, -1).split('|').map(c => c.trim())); h += table(R[0], R.slice(1)); i += R.length; continue;
      }
      if (NUM.test(x)) {
        const roman = /^[IVX]/.test(x), A = take(i, l => NUM.test(l) && /^[IVX]/.test(l) === roman).map(l => l.match(NUM).slice(1)); i += A.length;
        const sep = isPair && [' — ', ' : '].find(z => { const c = A[0][1].split(z).length; return c > 1 && A.every(a => a[1].split(z).length === c); });
        if (sep) {
          const rows = A.map(a => [a[0] + '.', ...a[1].split(sep)]), m = intro.match(/^(.*?)\s*\(([^()]*(?:\([^()]*\)[^()]*)*)\)\s*(:?)$/), hd = m && m[2].split(sep);
          if (hd && hd.length === rows[0].length - 1) { intro = m[1] + m[3]; flush(); h += table(['', ...hd], rows); } else { flush(); h += table(null, rows); }
        } else { flush(); h += it(A); }
        continue;
      }
      flush();
      if (i === s.length - 1 && i) h += '<p class="qz">' + esc(x) + '</p>'; else intro = x;
      i++;
    }
    flush(); return h;
  }
  // "A-3, B-1, C-4, D-2" lines up in columns so that the codes can be compared.
  const opt = t => { const c = String(t).split(/,\s*/); return c.length > 2 && c.every(x => /^[A-E]-\d$/.test(x)) ? '<span class="cd" style="--c:' + c.length + '">' + c.map(x => '<span>' + esc(x) + '</span>').join(' ') + '</span>' : '<span>' + esc(t) + '</span>'; };
  // list: [{ head, q: {s, o, a}, reason (text or list of lines), foot }]
  function ask(title, list) {
    const html = list.map(({ head, q }, i) => '<div class="qb" data-n="' + i + '"><h5>' + esc(head) + '</h5>' + (!q ? '<p>This question could not be loaded. Close this and try again.</p>' :
      stem(q.s) +
      '<ul class="qo">' + (q.o.length ? q.o : ['', '', '', '']).map((t, j) => '<li><button type="button" data-o="' + j + '"><span>(' + L[j] + ')</span> ' + opt(t) + '</button></li>').join('') + '</ul>' +
      '<button type="button" class="qs">I don\'t know. Show the answer</button><div class="qr" tabindex="-1" hidden></div>') + '</div>').join('');
    open({ title, html });
    list.forEach(({ q, reason, foot }, i) => {
      const box = panel.querySelector('.qb[data-n="' + i + '"]'); if (!q || !box) return;
      const k = 'ABCD'.indexOf(q.a), lines = Array.isArray(reason) ? reason : reason ? [reason] : [];
      const reveal = pick => {
        if (box.classList.contains('done')) return;
        box.classList.add('done');
        const li = box.querySelectorAll('.qo li'); li.forEach(x => { x.firstChild.disabled = true; });
        if (li[k]) li[k].classList.add('ok'); if (pick >= 0 && pick !== k && li[pick]) li[pick].classList.add('no');
        box.querySelector('.qs').hidden = true;
        const r = box.querySelector('.qr');
        r.innerHTML = '<p class="qa">' + (pick < 0 ? '' : pick === k ? '<b class="y">Correct.</b> ' : '<b class="x">Not correct.</b> You chose (' + L[pick] + '). ') +
          '<b>Answer: (' + (L[k] || '?') + ')</b>' + (q.o[k] ? ' ' + esc(q.o[k]) : '') + '</p>' + lines.map(x => '<p class="qw">' + esc(x) + '</p>').join('') +
          (foot ? '<p class="gk">' + esc(foot) + '</p>' : '');
        r.hidden = false; apply(box); r.focus({ preventScroll: true }); r.scrollIntoView({ block: 'nearest' });
      };
      box.querySelectorAll('.qo button').forEach(b => { b.onclick = () => reveal(+b.dataset.o); });
      box.querySelector('.qs').onclick = () => reveal(-1);
    });
  }
  function openPyq(ids, why) {
    why = why || {};
    Promise.all([loadWhy(), ...ids.map(id => year(id.split('-')[0]))]).then(([W, ...all]) => ask(ids.length > 1 ? 'Try these questions' : 'Try this question', ids.map((id, i) => {
      const [y, n] = id.split('-'), q = all[i][n];
      return { q, head: 'Prelims ' + y + ' · Question ' + n + (q && q.subj ? ' · ' + q.subj : ''), reason: why[id] || W[id], foot: y === '2026' ? 'Not yet checked against UPSC\'s final key for 2026.' : '' };
    })));
  }
  // A predicted question written for this card (item.fyq).
  const quiz = (q, sec) => ask('Future question', [{ q, head: 'Predicted, not a past question' + (sec ? ' · ' + sec : ''), reason: q.why }]);
  document.addEventListener('click', e => {
    const t = e.target.closest && e.target.closest('.g,button.pq'); if (!t) return;
    e.preventDefault(); e.stopPropagation();
    if (t.dataset.q) { let w = {}; try { w = JSON.parse(t.dataset.w || '{}'); } catch (x) { } openPyq(t.dataset.q.split(','), w); }
    else if (t.dataset.g) openTerm(t.dataset.g);
  });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') close(); if (e.key === 'Enter' && document.activeElement && document.activeElement.classList.contains('g')) document.activeElement.click(); });

  function watch(el) { if (!el) return; const run = () => ready.then(() => apply(el)); new MutationObserver(run).observe(el, { childList: true }); run(); }
  window.Gloss = { ready, apply, open, close, fmt, watch, openPyq, quiz };
  if (auto) document.addEventListener('DOMContentLoaded', () => ready.then(() => apply(document.body)));
})();
