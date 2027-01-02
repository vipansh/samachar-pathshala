#!/usr/bin/env python3
"""Write docs/pyq/<year>.json from pyq-analysis/data/master.json so the site can show any past
Prelims question (stem, options, answer) when the reader taps an 'Asked 2024' note or a '2024 Q46' reference.
Run after the PYQ data changes: python3 tools/build_pyq.py"""
import json, re, os, collections
here = os.path.dirname(os.path.abspath(__file__))
M = json.load(open(os.path.join(here, '..', 'pyq-analysis', 'data', 'master.json')))
F = {(str(f['Year']), str(f['Q No.'])): f for f in json.load(open(os.path.join(here, '..', 'pyq-analysis', 'data', 'final.json')))}
OUT = os.path.join(here, '..', 'docs', 'pyq'); os.makedirs(OUT, exist_ok=True)
OPT = re.compile(r'\(a\)\s*(.*?)\s*\(b\)\s*(.*?)\s*\(c\)\s*(.*?)\s*\(d\)\s*(.*)$', re.S | re.I)

OPT2 = re.compile(r'(?:(?<=\s)|(?<=[.?:]))\(?\s*a\s*\)\s*(.*?)\s*\(?\s*b\s*\)\s*(.*?)\s*\(?\s*c\s*\)\s*(.*?)\s*\(?\s*d\s*\)\s*(.*)$', re.S | re.I)
# The source text of some old papers lost the statement numbers. Cleaned stems for the questions linked on the site.
FIX = json.load(open(os.path.join(here, '..', 'pyq-analysis', 'data', 'stem_fixes.json')))
# Topic labels that would give the answer away before the question is tried.
SAFE = json.load(open(os.path.join(here, '..', 'pyq-analysis', 'data', 'safe_topics.json')))

OFIX = json.load(open(os.path.join(here, '..', 'pyq-analysis', 'data', 'option_fixes.json')))
# Column headings of the "consider the following pairs" questions (the source text runs them together).
HEADS = json.load(open(os.path.join(here, '..', 'pyq-analysis', 'data', 'pair_heads.json')))
ROM = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII']
ASK = (r'(?<=\S) (?=(?:Which (?:of|one|among|statement)|How many|In how many|On how many|Through how many|In which|Select the|What is (?:the|this)|Who (?:of|among)|'
       r'With reference to the States mentioned|At the present level|The phenomenon of|Keshab Chandra Sen is|The Cabinet Committee on|In India, which|To reduce the chance|'
       r'India is a member of which|In the making of|For the horizontal|Green hydrogen is expected|Parasitoid species are|Andes mountains pass|Coal gasification technology can|'
       r'For a constitutional amendment with|The correct sequence of these|In the recent past, which|The above statements have)\b)')

def chain(s, labels):
    """Cut s before 1., 2., 3. ... (or I., II. ...) when they come in order; at least two are needed."""
    pos, p = [], 0
    for n in labels:
        m = re.compile(r'(?:^|(?<=\s))' + n + r' ?\. ?(?=[^\s\d]|(?<=\s)\d)').search(s, p)
        if not m: break
        pos.append(m); p = m.end()
    if len(pos) < 2: return None
    out = [s[:pos[0].start()].strip()]
    for i, m in enumerate(pos):
        out.append(f"{labels[i]}. " + s[m.end():pos[i + 1].start() if i + 1 < len(pos) else len(s)].strip())
    return [x for x in out if x]

def lines(stem):
    """Stem -> intro line(s), one line per statement, closing question. Special lines the site lays out:
    '| a | b |' = table row (first row is the heading); 'List I (...)' + 'A. ..' + 'List II (...)' + '1. ..' = two lists side by side."""
    s = re.sub(r'\s+', ' ', stem).strip()
    if '| :---' in s or '| ---' in s:
        i, j = s.index('|'), s.rindex('|') + 1
        rows = [r for r in re.split(r'(?<=\|) (?=\|)', s[i:j]) if not re.match(r'\|[\s:|-]+\|$', r)]
        return [s[:i].strip()] + [re.sub(r'^\| Sl\. No\. \|', '| |', r) for r in rows] + [s[j:].strip()]
    m = re.search(r'^(.*?) ?List[ -]I (\(.*?\)) (A\..*?) List[ -]II (\(.*?\)) (1\..*?) ?Code ?: ?$', s)
    if m:
        intro = re.sub(r' ?: ?$', ':', m[1])
        return [intro, 'List I ' + m[2]] + chain(m[3], list('ABCDE')) + ['List II ' + m[4]] + chain(m[5], [str(n) for n in range(1, 7)])
    if re.search(r'Statement[- ]?(?:I{1,3}|\d)\s*:', s):
        s = re.sub(r' (?=Statement[- ]?(?:I{1,3}|\d)\s*:)', '\n', s)
        s = re.sub(r'(?<=[a-z.:)\d]) (?=(?:Which of|Which one|How many|Select the|Which statement)\b)', '\n', s)
        return [x.strip() for x in s.split('\n') if x.strip()]
    c = chain(s, [str(n) for n in range(1, 13)]) or chain(s, ROM)
    if not c:
        return [x.strip() for x in re.sub(r'(?<=[a-z.:)\d]) (?=(?:Which of|Which one|Which among|How many|Select the|Which statement)\b)', '\n', s).split('\n') if x.strip()]
    r = chain(c[0], ROM) if re.match(r'1\. ', c[1]) else None   # statements I, II with a second list 1, 2 below them
    if r: c = r[:-1] + re.split(ASK, r[-1]) + c[1:]
    return c[:-1] + [x.strip() for x in re.split(ASK, c[-1]) if x.strip()]

OCR = [('Cnsider', 'Consider'), ('Tiley are', 'They are'), ('rich In ', 'rich in '), ('transrmigration', 'transmigration'), ('of PH', 'of pH'), ('Theo-sophical', 'Theosophical'),
       ('1. ’Photo', '1. ‘Photo'), ('of these decreasing', 'of these in the decreasing'), ('(Loktak)Lake', '(Loktak) Lake'), ('50 cm 250 cm', '50 cm and 250 cm')]

def lead(s):
    """'Consider the following statements: A digital signature is' -> two lines, so the lead-in is not lost in the intro."""
    m = re.match(r'(Consider the following(?: statements?)? ?:|Which of the following statements is/are correct\?) (?=\S)', s[0]) if len(s) > 2 and re.match(r'(?:1|I)\. ', s[1]) else None
    return [m[1], s[0][m.end():]] + s[1:] if m else s

def tidy(s):
    for a, b in OCR: s = s.replace(a, b)
    s = re.sub(r'\bis ?/ ?are\b', 'is/are', s); s = re.sub(r'\bwas ?/ ?were\b', 'was/were', s)
    s = re.sub(r'(?<=\w) ([?;])', r'\1', s); s = re.sub(r'(?<=[a-z\d)]) ,(?=\s?\S)', ',', s)
    return re.sub(r' :$', ':', s)

def option(o):
    if re.fullmatch(r'[\d, .]*(?:and|only|[\d, .])*', o):
        o = re.sub(r'\s*,\s*', ', ', o); o = re.sub(r'(?<=\d)(?=and|only)|(?<=and)(?=\d)', ' ', o)
        o = re.sub(r'(\d),? (\d) and', r'\1, \2 and', o).rstrip('.')
    return tidy(re.sub(r'\s+', ' ', o).strip())

def pairs(k, s):
    """'A : B' pair questions: one separator and the column headings in brackets after the intro."""
    j = next((n for n, l in enumerate(s) if re.match(r'(?:\d|[IVX]+)\. ', l)), None)
    if j and all(x.count(' | ') == 1 and x[0] != '|' for x in s[j:-1]):   # 'pairs: Items | Category' in two 2024 papers
        m = re.match(r'(.*pairs): (.*)$', s[j - 1]); s = [x.replace(' | ', ' : ') for x in s]; s[j - 1] = f"{m[1]} ({m[2].replace(' | ', ' : ')}):"; return s
    if k not in HEADS or j is None: return s
    s = list(s); intro = s[j - 1]; h = HEADS[k]
    m = re.search(r'(?i)^(.*?(?:pairs|information|correctly matched ?\??|in them|sports awards)) ?:?', intro)
    q = '?' if intro[:m.end()].rstrip(' :').endswith('?') else ''
    s[j - 1] = m[1].rstrip(' ?:') + q + (f' ({h})' if h else '') + (':' if not q else '')
    for n in range(j, len(s)):
        if re.match(r'(?:\d|[IVX]+)\. ', s[n]) and ' : ' not in s[n]: s[n] = re.sub(r' - | ?: ?', ' : ', s[n], count=1)
    return s

def build():
    by = collections.defaultdict(dict); ok = 0
    for q in M:
        t = re.sub(r'\s+', ' ', q['text']).strip(); m = OPT.search(t) or OPT2.search(t)
        f = F.get((str(q['year']), str(q['n'])), {})
        d = dict(a=(q.get('answer') or '').strip().upper()[:1], subj=f.get('Subject', ''), topic=f.get('Topic', ''))
        if m and all(len(x) < 400 for x in m.groups()):
            d['s'] = lines(t[:m.start()]); d['o'] = [x.strip() for x in m.groups()]; ok += 1
        else:
            d['s'] = lines(t); d['o'] = []
        k = f"{q['year']}-{q['n']}"
        d['s'] = lead([tidy(x) for x in pairs(k, FIX.get(k, d['s']))]); d['o'] = [option(x) for x in OFIX.get(k, d['o'])]; d['topic'] = SAFE.get(k, d['topic'])
        by[str(q['year'])][str(q['n'])] = d
    for y, qs in by.items():
        json.dump(qs, open(os.path.join(OUT, y + '.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    return by, ok

if __name__ == '__main__':
    by, ok = build()
    print(len(by), 'years;', sum(len(v) for v in by.values()), 'questions;', ok, 'with four options parsed;',
          sum(1 for v in by.values() for q in v.values() if q['a'] in 'ABCD' and q['a']), 'with an answer key')
