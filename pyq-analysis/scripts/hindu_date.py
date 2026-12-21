#!/usr/bin/env python3
"""usage: hindu_date.py URL [URL...]  -> prints JSON per URL with title, published, modified, from page metadata"""
import sys,re,json,subprocess,html
for u in sys.argv[1:]:
    try:
        h=subprocess.run(['curl','-sSL','-m','25','-A','Mozilla/5.0',u],capture_output=True,text=True,errors='ignore').stdout
    except Exception as e:
        print(json.dumps({'url':u,'error':str(e)})); continue
    def meta(p):
        m=re.search(r'<meta[^>]+(?:property|name|itemprop)="%s"[^>]+content="([^"]+)"'%p,h) or re.search(r'<meta[^>]+content="([^"]+)"[^>]+(?:property|name|itemprop)="%s"'%p,h)
        return m.group(1) if m else None
    pub=meta('article:published_time') or meta('datePublished') or meta('publish-date')
    mod=meta('article:modified_time') or meta('dateModified')
    lj=re.search(r'"datePublished"\s*:\s*"([^"]+)"',h); lm=re.search(r'"dateModified"\s*:\s*"([^"]+)"',h)
    t=re.search(r'<title>(.*?)</title>',h,re.S)
    print(json.dumps({'url':u,'title':html.unescape(t.group(1).strip()) if t else None,'published_meta':pub,'published_ld':lj.group(1) if lj else None,'modified':mod or (lm.group(1) if lm else None),'bytes':len(h)}))
