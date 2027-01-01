import subprocess,sys,os,pdfplumber,json,re,glob
pdf,outdir,prefix=sys.argv[1:4]
os.makedirs(outdir,exist_ok=True)
lst=subprocess.run(['pdfimages','-list',pdf],capture_output=True,text=True).stdout.split('\n')[2:]
rows=[l.split() for l in lst if l.strip()]
tmp='/tmp/pimg'; subprocess.run(['rm','-rf',tmp]); os.makedirs(tmp)
subprocess.run(['pdfimages','-png','-p',pdf,tmp+'/x'])
files=sorted(glob.glob(tmp+'/x-*.png'))
# pair files with list rows (same order)
res={}
with pdfplumber.open(pdf) as P:
    tops={i:sorted([im['top'] for im in p.images]) for i,p in enumerate(P.pages)}
perpage={}
for r,f in zip(rows,files):
    page=int(r[0])-1; typ=r[2]
    if typ!='image': continue
    w,h=int(r[3]),int(r[4])
    if w<40 or h<40: continue
    k=perpage.get(page,0); perpage[page]=k+1
    top=tops.get(page,[0]*99)[k] if k<len(tops.get(page,[])) else 0
    name=f'{prefix}-p{page+1}-{k+1}.png'
    os.replace(f,os.path.join(outdir,name))
    res.setdefault(page,[]).append((top,name))
print(json.dumps(res))
