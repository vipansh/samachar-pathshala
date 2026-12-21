import re,html,json,sys
y=sys.argv[1]; h=open(f'/home/claude/dl/old/f{y}.html',errors='ignore').read()
t=re.sub(r'<(script|style)[^>]*>.*?</\1>','',h,flags=re.S); t=re.sub(r'<br\s*/?>|</p>|</li>|</div>|</tr>','\n',t); t=html.unescape(re.sub(r'<[^>]+>','',t))
t=re.sub(r'[ \t\xa0]+',' ',t); t=re.sub(r'\n\s*\n+','\n',t)
parts=re.split(r'(?:\n|Paper)\s*Q\.?\s*(\d+)\s*\)',t)
qs=[]
for i in range(1,len(parts),2):
    n=int(parts[i]); body=parts[i+1]
    ans=re.search(r'Answer\s*:?\s*([A-D])',body,re.I)
    body=re.split(r'Answer\s*:',body)[0].strip()
    qs.append({'year':int(y),'n':n,'text':body,'answer':ans.group(1).upper() if ans else ''})
d={}
for q in qs: d.setdefault(q['n'],q)
qs=[d[k] for k in sorted(d)]
json.dump(qs,open(f'/home/claude/data/q{y}.json','w'),ensure_ascii=False,indent=1)
print(y,len(qs),[k for k in range(1,101) if k not in d])
