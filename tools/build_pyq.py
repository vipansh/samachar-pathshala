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

def lines(stem):
    s = re.sub(r'\s+', ' ', stem).strip()
    s = re.sub(r' (?=Statement[- ]?(?:I{1,3}|\d)\s*:)', '\n', s)
    s = re.sub(r' (?=(?:\d{1,2}|I{1,3}|IV|V|VI)\. [A-Z‘\'"“(])', '\n', s)
    s = re.sub(r'(?<=[a-z.:)\d]) (?=(?:Which of|Which one|Which among|How many|Select the|Which statement)\b)', '\n', s)
    return [x.strip() for x in s.split('\n') if x.strip()]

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
        d['s'] = FIX.get(k, d['s']); d['topic'] = SAFE.get(k, d['topic'])
        by[str(q['year'])][str(q['n'])] = d
    for y, qs in by.items():
        json.dump(qs, open(os.path.join(OUT, y + '.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    return by, ok

if __name__ == '__main__':
    by, ok = build()
    print(len(by), 'years;', sum(len(v) for v in by.values()), 'questions;', ok, 'with four options parsed;',
          sum(1 for v in by.values() for q in v.values() if q['a'] in 'ABCD' and q['a']), 'with an answer key')
