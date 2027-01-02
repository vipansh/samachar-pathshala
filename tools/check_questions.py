#!/usr/bin/env python3
# Serve docs/ on port 8765 first. Draws every one of the 1,500 past questions in the real panel; look for overflow, lost text and raw markers
from playwright.sync_api import sync_playwright as P
import json,glob,re
D={f"{f[-9:-5]}-{k}":q for f in sorted(glob.glob('docs/pyq/20*.json')) for k,q in json.load(open(f)).items()}
with P() as p:
    b=p.chromium.launch();bad=[];c={'list':0,'table':0,'match':0}
    for w in (1200,390):
        g=b.new_page(viewport={'width':w,'height':900});g.goto('http://localhost:8765/one-pager/index.html');g.wait_for_timeout(600)
        for i,q in D.items():
            g.evaluate("i=>Gloss.openPyq([i])",i);y,k=i.split("-");g.wait_for_function("h=>{const e=document.querySelector('#gp h5');return e&&(e.textContent+' ').startsWith(h)}",arg=f"Prelims {y} · Question {k} ",polling=5)
            r=g.evaluate("""()=>{const a=document.querySelector('#gp aside');return {t:a.querySelector('.gt').textContent,o:a.scrollWidth-a.clientWidth,l:a.querySelectorAll('.ql').length,b:a.querySelectorAll('.qt').length,m:a.querySelectorAll('.qm').length,n:a.querySelectorAll('.qo button').length,tw:[...a.querySelectorAll('.tw')].some(x=>x.scrollWidth>x.clientWidth+1)}}""")
            n=lambda s:re.sub(r'[^a-z]','',s.lower())
            want=n(''.join(q['s']+q['o']));
            miss=[l for l in q['s']+q['o'] if not all(n(x) in n(r['t']) for x in re.split(r' — | : |\|',l))]
            if r['o']>1 or r['n']!=4 or miss or '|' in r['t']: bad.append((w,i,r['o'],r['n'],miss[:1]))
            if r['tw']: bad.append((w,i,'table scrolls'))
            if w==1200: c['list']+=r['l']>0;c['table']+=r['b']>0;c['match']+=r['m']>0
    print(c, len(bad), 'to look at:', bad[:20])
    b.close()
