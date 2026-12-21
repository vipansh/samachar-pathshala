import re,json,sys
for y in sys.argv[1:]:
    h=open(f'/home/claude/dl/old/d{y}.html',errors='ignore').read()
    qs=[]
    for b in re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>',h,re.S):
        try: d=json.loads(b)
        except Exception: continue
        def walk(o):
            if isinstance(o,dict):
                if o.get('@type')=='Question' and 'text' in o: qs.append(o)
                for v in o.values(): walk(v)
            elif isinstance(o,list):
                for v in o: walk(v)
        walk(d)
    out=[];seen=set()
    for q in qs:
        k=q['text'][:100]
        if k in seen: continue
        seen.add(k)
        ans=''
        aa=q.get('acceptedAnswer')
        if isinstance(aa,dict): ans=aa.get('position','') or ''
        out.append({'year':int(y),'n':q.get('position'),'text':q['text'],'opts':[(a.get('position'),a.get('text')) for a in q.get('suggestedAnswer',[])],'answer':ans,'dalvoy_tag':q.get('educationalAlignment',{}).get('targetName'),'id':q.get('@id')})
    json.dump(out,open(f'/home/claude/data/dalvoy{y}.json','w'),ensure_ascii=False,indent=0)
    ns=[o['n'] for o in out]
    print(y,len(out),'positions',min(ns) if ns else None,max(ns) if ns else None,'dups',len(ns)-len(set(ns)))
