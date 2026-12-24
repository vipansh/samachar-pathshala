#!/usr/bin/env python3
"""Find past Prelims questions (2012-2026) on a topic, to anchor a topic note in the PYQ pattern.

Usage: python3 tools/pyq_find.py "electoral roll" "Election Commission" [--full]
Prints year, Q no, subject, current-affairs link, news event, and the question text.
"""
import json, re, sys, os
here = os.path.dirname(os.path.abspath(__file__))
M = json.load(open(os.path.join(here, '..', 'pyq-analysis', 'data', 'master.json')))
F = json.load(open(os.path.join(here, '..', 'pyq-analysis', 'data', 'final.json')))
meta = {(f['Year'], f['Q No.']): f for f in F}
full = '--full' in sys.argv
kws = [k.lower() for k in sys.argv[1:] if not k.startswith('--')]
hits = []
for q in M:
    t = q['text'].lower()
    score = sum(1 for k in kws if k in t)
    if score:
        hits.append((score, q))
hits.sort(key=lambda x: (-x[0], -x[1]['year']))
for score, q in hits[:25]:
    f = meta.get((q['year'], q['n']), {})
    print(f"\n[{q['year']} Q{q['n']}] {f.get('Subject','')} | {f.get('Current-affairs link','')} | {f.get('News event','')[:80]} | ans {q.get('answer','')}")
    txt = q['text'] if full else q['text'][:400]
    print(re.sub(r'\s+', ' ', txt))
print(f"\n{len(hits)} hits for {kws}")
