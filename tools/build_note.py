#!/usr/bin/env python3
"""Build a topic note: Markdown source -> HTML (docs/notes/<name>.html) -> PDF (docs/notes/<name>.pdf).

Usage:  python3 tools/build_note.py docs/notes/<name>.md [more.md ...]
        python3 tools/build_note.py --all

The .md file is the source of truth. Edit it (for example, append to its "## Updates" section),
then rebuild. Needs pandoc, plus Chrome + Playwright for the PDF (skipped if unavailable).
"""
import pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
NOTES = ROOT / 'docs' / 'notes'
PRINT = ROOT / 'tools' / 'print_pdf.py'

CSS = """
@page{size:A4;margin:13mm 13mm 14mm}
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
@media screen{body{font-size:15px;line-height:1.55}h1{font-size:28px}h2{font-size:19px}h3{font-size:16px}table{font-size:14px}.sub{font-size:14px}.src{font-size:12px}.kw span{font-size:13px}}
"""

def build(md: pathlib.Path):
    name = md.stem
    html = NOTES / f'{name}.html'
    pdf = NOTES / f'{name}.pdf'
    css = NOTES / '_note.css'
    css.write_text(CSS)
    subprocess.run(['pandoc', str(md), '-f', 'gfm', '-t', 'html5', '-s', '--metadata', f'title={name}',
                    '--css', '_note.css', '--self-contained' if False else '--embed-resources', '-o', str(html)],
                   check=True, cwd=NOTES)
    # pandoc -s adds a <h1 class="title">; drop it since the md has its own H1
    t = html.read_text()
    t = t.replace(f'<h1 class="title">{name}</h1>', '')
    html.write_text(t)
    try:
        subprocess.run([sys.executable, str(PRINT), f'file://{html}', str(pdf)], check=True)
        pages = subprocess.run(['pdfinfo', str(pdf)], capture_output=True, text=True).stdout
        print(name, 'pages:', pages.split('Pages:')[1].split()[0] if 'Pages:' in pages else '?')
    except Exception as e:
        print(name, 'HTML built; PDF skipped:', e)

if __name__ == '__main__':
    args = sys.argv[1:]
    mds = sorted(NOTES.glob('*.md')) if args == ['--all'] else [pathlib.Path(a) for a in args]
    for m in mds:
        build(m.resolve())
