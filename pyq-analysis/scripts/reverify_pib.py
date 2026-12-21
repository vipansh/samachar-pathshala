import json,glob,subprocess,datetime as dt,concurrent.futures as cf
B='/home/claude'; dates=json.load(open(f'{B}/data/exam_dates.json'))
rows={}
for f in sorted(glob.glob(f'{B}/pib/out*.jsonl')):
    for ln in open(f):
        if ln.strip():
            r=json.loads(ln); rows[(r['year'],r['n'])]=r
found=[r for r in rows.values() if str(r.get('pib_status','')).startswith('Found (date')]
def chk(u):
    o=subprocess.run(['python3','-I',f'{B}/scripts/pib_date.py',u],capture_output=True,text=True).stdout
    try: return u,json.loads(o)
    except: return u,{}
with cf.ThreadPoolExecutor(6) as ex: meta=dict(ex.map(chk,sorted({r['pib_url'] for r in found})))
bad=[]
for r in found:
    ex=dt.date.fromisoformat(dates[str(r['year'])]); m=ex.month-18; y=ex.year+(m-1)//12; m=(m-1)%12+1
    lo=dt.date(y,m,min(ex.day,28)); p=meta.get(r['pib_url'],{}).get('published')
    if not p: bad.append((r['year'],r['n'],'nodate',r['pib_url'],r.get('pib_published'))); continue
    if not (lo<=dt.date.fromisoformat(p)<ex) or p!=r.get('pib_published'): bad.append((r['year'],r['n'],p,r.get('pib_published'),r['pib_url']))
print('pib found',len(found),'problems',len(bad)); [print(b) for b in bad]
