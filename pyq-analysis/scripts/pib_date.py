#!/usr/bin/env python3
"""usage: pib_date.py URL [URL...] -> JSON per URL: title, published (YYYY-MM-DD) read from the PIB page's release-date field"""
import sys,re,json,subprocess,html,datetime as dt
M={m:i+1 for i,m in enumerate(['JAN','FEB','MAR','APR','MAY','JUN','JUL','AUG','SEP','OCT','NOV','DEC'])}
for u in sys.argv[1:]:
    h=subprocess.run(['curl','-sSL','-m','25','-A','Mozilla/5.0',u],capture_output=True,text=True,errors='ignore').stdout
    pub=None
    m=re.search(r'ReleaseDateSubHead[^>]*>[^<]{0,200}?(\d{1,2}) ([A-Z]{3}) (\d{4})',h) or re.search(r'Posted On:\s*(\d{1,2}) ([A-Z]{3}) (\d{4})',h)
    if m: pub=dt.date(int(m.group(3)),M[m.group(2)],int(m.group(1))).isoformat()
    else:
        m=re.search(r'(\d{1,2})-([A-Za-z]+)-(\d{4}) \d{1,2}:\d{1,2} IST',h)
        if m:
            try: pub=dt.datetime.strptime(f"{m.group(1)}-{m.group(2)}-{m.group(3)}","%d-%B-%Y").date().isoformat()
            except ValueError: pass
    t=None
    for blk in re.findall(r'<h2[^>]*>(.*?)</h2>',h,re.S):
        x=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',blk))).strip()
        if len(x)>5: t=x; break
    for pat in ([] if t else [r'property="og:title" content="([^"]{5,300})"']) + [r'<h2[^>]*>\s*([^<]{5,300})',r'<title>\s*([^<]{3,300})',r'class="?ReleaseTitle"?[^>]*>\s*([^<]{5,300})']:
        mm=re.search(pat,h)
        if mm and mm.group(1).strip(): t=html.unescape(re.sub(r'\s+',' ',mm.group(1)).strip()); break
    mn=re.search(r'MinistryNameSubhead[^>]*>\s*([^<]{3,120})',h)
    mi=mn and type('o',(),{'group':lambda self,i: mn.group(1)})() or re.search(r'Ministry of [A-Z][A-Za-z ,&]+|Prime Minister\'s Office|President\'s Secretariat|Vice President\'s Secretariat|Cabinet[A-Za-z ]*|NITI Aayog',h)
    print(json.dumps({'url':u,'title':t,'published':pub,'ministry':mi.group(0).strip() if mi else None,'bytes':len(h)}))
