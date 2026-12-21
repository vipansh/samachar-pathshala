import json,re,os,sys
res={}
for y in sys.argv[1:]:
    d=f'/home/claude/ocr/{y}'
    if not os.path.exists(f'{d}/DONE'): print(y,'ocr not done'); continue
    ocr=' '.join(open(f'{d}/{f}').read() for f in os.listdir(d) if f.endswith('.txt')).lower()
    words=set(re.findall(r'[a-z]{5,}',ocr))
    qs=json.load(open(f'/home/claude/data/dalvoy{y}.json'))
    low=[]
    for q in qs:
        w=set(re.findall(r'[a-z]{5,}',q['text'].lower()))
        sc=len(w&words)/max(1,len(w)); q['ocr_match']=round(sc,2)
        if sc<0.7: low.append((q['n'],round(sc,2),q['text'][:70]))
    json.dump(qs,open(f'/home/claude/data/dalvoy{y}.json','w'),ensure_ascii=False,indent=0)
    print(y,'avg',round(sum(q['ocr_match'] for q in qs)/len(qs),2),'low',len(low)); [print('   ',l) for l in low[:8]]
