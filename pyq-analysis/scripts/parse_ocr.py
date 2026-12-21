import sys,re,os,json
y=sys.argv[1]; d=f'/home/claude/ocr/{y}_cols'
txt='\n'.join(open(f'{d}/{f}').read() for f in sorted(os.listdir(d)) if f.endswith('.txt'))
lines=txt.split('\n')
qs={}; cur=None; expect=1
for ln in lines:
    m=re.match(r'^\s*[\'"‘]?(\d{1,3})\s*[\.,]\s+(\S.*)$',ln)
    if m:
        n=int(m.group(1))
        if expect<=n<=expect+6 and n not in qs:
            cur=n; qs[n]=[m.group(2)]; expect=n+1; continue
    if cur: qs[cur].append(ln)
out=[]
for n in sorted(qs):
    if n>100: continue
    t='\n'.join(qs[n])
    t=re.sub(r'\n[A-Z0-9][A-Z0-9-]{4,}/\d+[A-Z]?\s*\n','\n',t)  # footer code
    t=re.sub(r'\n{2,}','\n',t).strip()
    out.append({'year':int(y),'n':n,'text':t,'answer':''})
json.dump(out,open(f'/home/claude/data/q{y}.json','w'),ensure_ascii=False,indent=1)
print(y,len(out),'missing',[k for k in range(1,101) if k not in qs])
