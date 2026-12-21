import json,glob,subprocess,datetime as dt,concurrent.futures as cf
B='/home/claude'; dates=json.load(open(f'{B}/data/exam_dates.json'))
rows=[]
for f in glob.glob(f'{B}/results/*.jsonl'):
    for ln in open(f):
        if ln.strip(): rows.append(json.loads(ln))
urls=sorted({r['hindu_url'] for r in rows if r.get('hindu_url')})
def chk(u):
    out=subprocess.run(['python3','-I',f'{B}/scripts/hindu_date.py',u],capture_output=True,text=True).stdout
    try: return u,json.loads(out)
    except: return u,{}
with cf.ThreadPoolExecutor(8) as ex: meta=dict(ex.map(chk,urls))
json.dump(meta,open(f'{B}/data/url_meta.json','w'))
bad=[]
for r in rows:
    u=r.get('hindu_url'); 
    if not u or not str(r.get('hindu_status','')).startswith('Found (date'): continue
    m=meta.get(u,{}); p=(m.get('published_meta') or m.get('published_ld') or '')[:10]
    ex=dt.date.fromisoformat(dates[str(r['year'])])
    start=(ex.replace(day=1)-dt.timedelta(days=1)) # approx
    if not p: bad.append((r['year'],r['n'],'no date',u)); continue
    pd=dt.date.fromisoformat(p)
    lo=dt.date(ex.year-1 if ex.month>6 else ex.year-2, (ex.month+6-1)%12+1 if ex.month>6 else ex.month+6, min(ex.day,28))
    if not (lo<=pd<ex) or p!=str(r.get('hindu_published',''))[:10] or 'thehindu.com' not in u.split('/')[2] or u.split('/')[2]!='www.thehindu.com':
        bad.append((r['year'],r['n'],p,r.get('hindu_published'),u))
print('found rows',sum(1 for r in rows if str(r.get('hindu_status','')).startswith('Found (date')),'urls',len(urls),'problems',len(bad))
for b in bad: print(b)
