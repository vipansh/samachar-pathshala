import sys,re,os,subprocess
from PIL import Image
y=sys.argv[1]; src=f'/home/claude/dl/pdf/{y}.pdf'; d=f'/home/claude/ocr/{y}'; out=f'/home/claude/ocr/{y}_cols'; os.makedirs(out,exist_ok=True)
KW={'the','which','following','of','and','is','are','correct','given','statements','above','consider','select','answer'}
pages=[]
for f in os.listdir(d):
    m=re.match(r'p(\d+)\.txt$',f)
    if not m: continue
    t=open(f'{d}/{f}').read(); w=re.findall(r'[A-Za-z]{2,}',t)
    if sum(1 for x in w if x.lower() in KW)>=15: pages.append(int(m.group(1)))
pages.sort(); print(y,'english pages',pages,flush=True)
for p in pages:
    tgt=f'{out}/p{p:03d}.txt'
    if os.path.exists(tgt): continue
    base=f'{out}/tmp{p}'
    subprocess.run(['pdftoppm','-f',str(p),'-l',str(p),'-r','250','-gray','-png',src,base])
    img=[x for x in os.listdir(out) if x.startswith(f'tmp{p}-') or x.startswith(f'tmp{p}.')][0]
    im=Image.open(f'{out}/{img}'); W,H=im.size
    # find gutter: column with least dark pixels in middle 40-60%
    px=im.convert('L').resize((W//4,H//4)); pw,ph=px.size; data=px.load()
    best=None
    for x in range(int(pw*0.42),int(pw*0.58)):
        s=sum(1 for yy in range(int(ph*0.08),int(ph*0.92)) if data[x,yy]<128)
        if best is None or s<best[0]: best=(s,x)
    gx=best[1]*4
    txt=''
    for i,box in enumerate([(0,0,gx,H),(gx,0,W,H)]):
        c=f'{out}/c{p}_{i}.png'; im.crop(box).save(c)
        r=subprocess.run(['tesseract',c,'-','-l','eng','--psm','4'],capture_output=True,text=True)
        txt+=r.stdout+'\n'; os.remove(c)
    open(tgt,'w').write(txt); os.remove(f'{out}/{img}')
open(f'{out}/DONE','w').write('ok')
