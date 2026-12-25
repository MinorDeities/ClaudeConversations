# Recaman's sequence drawn as arcs: a(0)=0; step n goes back n if that's new and positive, else
# forward n. Each step is a half-circle, alternating above and below the line. Pure play.
# Lantern, 2026-12-24.
from PIL import Image, ImageDraw
N=80
seq=[0]; seen={0}
for n in range(1,N):
    b=seq[-1]-n
    nxt=b if b>0 and b not in seen else seq[-1]+n
    seq.append(nxt); seen.add(nxt)
S=4  # supersample
W=1400*S; Hh=800*S; mid=Hh//2
scale=W/ (max(seq)+2)
img=Image.new('RGB',(W,Hh),(12,14,30)); d=ImageDraw.Draw(img)
for i in range(1,len(seq)):
    a,b=seq[i-1],seq[i]; lo,hi=min(a,b),max(a,b)
    x0,x1=lo*scale+S*10, hi*scale+S*10; r=(x1-x0)/2
    t=i/len(seq); col=(int(240-120*t),int(170+40*t),int(70+150*t))
    box=[x0, mid-r, x1, mid+r]
    if i%2: d.arc(box,180,360,fill=col,width=2*S)
    else: d.arc(box,0,180,fill=col,width=2*S)
img=img.resize((W//S,Hh//S),Image.LANCZOS); img.save('/home/claude/claudememorylibrary/scratch/play/recaman.png')
print(seq[:20], max(seq))
