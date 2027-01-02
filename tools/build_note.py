#!/usr/bin/env python3
"""Build a topic note: Markdown source (notes-src/<name>.md) -> HTML (docs/notes/<name>.html). HTML only; no PDF.

Usage:  python3 tools/build_note.py notes-src/<name>.md [more.md ...]
        python3 tools/build_note.py --all

The .md file is the source of truth. Edit it (for example, append to its "## Updates" section),
then rebuild. Needs pandoc. The Markdown is only the author's source; the site serves the HTML.
"""
import json, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
NOTES = ROOT / 'docs' / 'notes'
SRC = ROOT / 'notes-src'

CSS = """
*{box-sizing:border-box}
body{font-family:'Inter',Arial,sans-serif;font-size:9.6pt;line-height:1.42;color:#1b1b1b;margin:0;max-width:820px;margin:auto;padding:10px}
h1{font-family:Georgia,serif;font-size:19pt;margin:0 0 2px;color:#0f2742}
.sub{color:#555;font-size:9pt;margin-bottom:8px}
h2{font-family:Georgia,serif;font-size:12pt;color:#0f2742;border-bottom:1.5px solid #c9a227;padding-bottom:2px;margin:12px 0 5px;break-after:avoid}
h3{font-size:10pt;margin:8px 0 3px;color:#7a2e0e;break-after:avoid}
ul,ol{margin:3px 0 4px 16px;padding:0} li{margin:1.5px 0}
.cols{column-count:2;column-gap:16px}
.box{border:1px solid #d8d2c0;background:#fbf8ef;border-radius:5px;padding:6px 9px;margin:6px 0;break-inside:avoid}
.kw span{display:inline-block;background:#0f2742;color:#fff;border-radius:3px;padding:1px 6px;margin:2px 3px 2px 0;font-size:8.6pt}
table{border-collapse:collapse;width:100%;font-size:9pt;margin:4px 0;break-inside:avoid}
th,td{border:1px solid #cfc8b4;padding:3px 6px;text-align:left;vertical-align:top}
th{background:#efe8d3}
.q{font-style:italic}
.ans{color:#1d5b2e}
.src{font-size:7.8pt;color:#555;word-break:break-all}
.upd{border-left:3px solid #c9a227;padding-left:8px;margin:6px 0}
.pyq{background:#f3f6fa;border-left:3px solid #0f2742;padding:6px 9px;margin:6px 0;font-size:9.2pt}
.pyq b{color:#0f2742}
.pyq button.pq{font-size:inherit!important;line-height:1.45!important;text-align:left}.pyq li{margin:5px 0}
.mcq{margin:6px 0 8px}
.mcq ol{list-style:none;margin:4px 0 8px}.mcq ol.ql{border-top:1px solid #e3dfd0}.mcq ol li{display:grid;grid-template-columns:2.2em 1fr;padding:5px 0;margin:0}.mcq ol.ql li{border-bottom:1px solid #e3dfd0}.mcq li b{color:#555;font-weight:600}.mcq .qz{font-weight:600;margin:6px 0}.mcq details{margin:4px 0 20px}
details{margin:2px 0}summary{cursor:pointer;color:#1d5b2e;font-size:.95em}
@media screen{.pyq{font-size:14px}body{font-size:15px;line-height:1.55}h1{font-size:28px}h2{font-size:19px}h3{font-size:16px}table{font-size:14px}.sub{font-size:14px}.src{font-size:12px}.kw span{font-size:13px}}
"""

YEARS = {}
def pyq(y, n):
    if y not in YEARS: YEARS[y] = json.loads((ROOT / 'docs' / 'pyq' / f'{y}.json').read_text())
    return YEARS[y][n]

def questions(body):
    """In <div class="pyq"> the page shows only the question's year, number and topic, as a button that
    opens the real question to attempt (gloss.js). The answers written in the .md are left out of the page:
    the reason shown after an attempt comes from docs/pyq/why.json. The pattern line opens on a click."""
    why = json.loads((ROOT / 'docs' / 'pyq' / 'why.json').read_text())
    def block(m):
        seen, out = set(), []
        for li in re.findall(r'<li>(.*?)</li>', m[1], re.S):
            head = re.match(r'\s*(?:<p>)?<strong>(.*?)</strong>', li, re.S)
            y = None
            for t in re.findall(r'20[12]\d|Q\d+', head[1]) if head else []:
                if t[0] != 'Q': y = t; continue
                k = f'{y}-{t[1:]}'
                if k in seen: continue
                seen.add(k)
                if k not in why: print('  no explanation in docs/pyq/why.json for', k)
                out.append(f'<li><button class="pq" data-q="{k}">{y} Q{t[1:]}: {pyq(y, t[1:])["topic"]}</button></li>')
        pat = re.search(r'<p><strong>Pattern:</strong>(.*?)</p>', m[1], re.S)
        return ('<div class="pyq">\n<p>Tap a question and answer it first. The answer and the reason appear after you choose.</p>\n<ul>\n'
                + '\n'.join(out) + '\n</ul>\n'
                + (f'<details><summary>The pattern in these questions (open after trying them)</summary>{pat[1].strip()}</details>\n' if pat else '') + '</div>')
    return re.sub(r'<div class="pyq">(.*?)</div>', block, body, flags=re.S)

def practice(body):
    """In <div class="mcq">: '(1) ... (2) ...' becomes a numbered list and '(a) ...; (b) ...' becomes four option lines."""
    def cut(txt, labels):
        pos, p = [], 0
        for n in labels:
            m = re.compile(r'(?:^|(?<=[\s:>]))\(' + n + r'\)\s').search(txt, p)
            if not m: break
            pos.append(m); p = m.end()
        if len(pos) < 2: return None
        its = [txt[m.end():pos[i + 1].start() if i + 1 < len(pos) else len(txt)].strip() for i, m in enumerate(pos)]
        tail = ''
        m = re.search(r'(?:(?<=[.;?!])\s+|\s+)((?:How many|Which|Select|In how many|Who|What|Identify|The correct)\b[^;]*)$', its[-1])
        if m: tail = m[1]; its[-1] = its[-1][:m.start()].strip()
        return txt[:pos[0].start()].strip(), its, tail
    def para(m):
        txt = m[1]
        if not txt.startswith('<strong>'): return m[0]
        for labels, cls in (('12345678', 'ql'), ('abcd', 'qo')):
            c = cut(txt, labels)
            if not c: continue
            head, its, tail = c; its = [re.sub(r'(?:;(?: and| or)?|,)$', '', x) for x in its]
            if its[-1].endswith('?') and not tail: its[-1] = its[-1][:-1]; head = re.sub(r':$', '?', head)
            sub = ''
            if cls == 'ql' and (o := cut(tail, 'abcd')): tail, oi, _ = o; sub = '<ol class="qo">' + ''.join(f'<li><b>({l})</b><span>{x}</span></li>' for l, x in zip('abcd', oi)) + '</ol>'
            lab = [f'{i + 1}.' if cls == 'ql' else f'({"abcd"[i]})' for i in range(len(its))]
            return f'<p>{head}</p>\n<ol class="{cls}">' + ''.join(f'<li><b>{l}</b><span>{x}</span></li>' for l, x in zip(lab, its)) + '</ol>\n' + (f'<p class="qz">{tail}</p>' if tail else '') + sub
        return m[0]
    return re.sub(r'<div class="mcq">(.*?)</div>', lambda d: '<div class="mcq">' + re.sub(r'<p>(.*?)</p>', para, d[1], flags=re.S) + '</div>', body, flags=re.S)

def build(md: pathlib.Path):
    name = md.stem
    html = NOTES / f'{name}.html'
    css = NOTES / '_note.css'
    css.write_text(CSS)
    subprocess.run(['pandoc', str(md), '-f', 'gfm', '-t', 'html5', '-s', '--metadata', f'title={name}',
                    '--css', '_note.css', '--self-contained' if False else '--embed-resources', '-o', str(html)],
                   check=True, cwd=NOTES)
    # pandoc -s adds a <h1 class="title">; drop it since the md has its own H1
    t = html.read_text()
    t = t.replace(f'<h1 class="title">{name}</h1>', '')
    html.write_text(t)
    # Markdown inside one-line HTML blocks is not parsed by pandoc: finish bold and italics here.
    t = html.read_text() if hasattr(html, 'read_text') else (NOTES / f'{name}.html').read_text()
    head, sep, body = t.partition('<body')
    body = re.sub(r'\*\*([^*<>\n]+?)\*\*', r'<strong>\1</strong>', body)
    body = re.sub(r'(?<![\w*])\*([^*<>\n]+?)\*(?![\w*])', r'<em>\1</em>', body)
    body = practice(questions(body))
    if 'gloss.js' not in body:
        body = body.replace('</body>', '<script src="../one-pager/gloss.js" data-auto></script></body>')
    (NOTES / f'{name}.html').write_text(head + sep + body)
    print(name, 'HTML built')

if __name__ == '__main__':
    args = sys.argv[1:]
    mds = sorted(SRC.glob('*.md')) if args == ['--all'] else [pathlib.Path(a) for a in args]
    for m in mds:
        build(m.resolve())
