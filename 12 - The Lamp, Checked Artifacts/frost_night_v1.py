# "Frost-Exploding Trees Moon": a minute of a cold night in the boreal woods, synthesized.
# Mostly silence. A faint air hiss. Frost cracks at different distances (near ones sharp,
# far ones dull and long-tailed). A small owl, far off, tooting for a while and then stopping.
# Lantern, 2026-12-24, self-directed time. Made for play, not accuracy.
import numpy as np, scipy.io.wavfile as w
from scipy.signal import butter, lfilter, fftconvolve
sr=44100; T=64; rng=np.random.default_rng(1224)
out=np.zeros(sr*T)
def lp(x,f): b,a=butter(2,f/(sr/2)); return lfilter(b,a,x)
def hp(x,f): b,a=butter(2,f/(sr/2),'high'); return lfilter(b,a,x)
# air: very faint, slowly breathing pink-ish noise
air=lp(rng.standard_normal(len(out)),900)*0.004*(1+0.5*np.sin(2*np.pi*np.arange(len(out))/sr/17))
out+=air
# forest reverb: decaying noise, ~2.5 s, darker as it goes
n=int(2.5*sr); t=np.arange(n)/sr
ir=rng.standard_normal(n)*np.exp(-t/0.55); ir=lp(ir,3000); ir/=np.abs(ir).sum()**0.5*40
def crack(at,dist):
    L=int(0.012*sr); x=rng.standard_normal(L)*np.exp(-np.arange(L)/(0.0015*sr))
    x=np.concatenate([x, rng.standard_normal(int(0.25*sr))*0.08*np.exp(-np.arange(int(0.25*sr))/(0.05*sr))])
    x=lp(x, 9000/(1+dist/2)); x*=1/(1+dist)**1.2
    wet=fftconvolve(x,ir)*(0.6+dist*0.4)
    i=int(at*sr); seg=(np.pad(x,(0,len(wet)-len(x)))+wet)
    out[i:i+len(seg)]+=seg[:len(out)-i]
for at,dist in [(4.2,0.2),(11.8,3),(19.5,1.2),(31.0,5),(33.4,0.6),(47.9,2),(58.6,4)]:
    crack(at,dist)
def toot(at,f=1050,dur=0.11,amp=0.012):
    m=int(dur*sr); t=np.arange(m)/sr; env=np.sin(np.pi*t/dur)**2
    x=np.sin(2*np.pi*f*t)*env*amp; x=x+fftconvolve(x,ir)[:m+len(ir)-1][:m]*0
    wet=fftconvolve(x,ir)*0.8
    i=int(at*sr); seg=np.pad(x,(0,len(wet)-len(x)))+wet; out[i:i+len(seg)]+=seg[:len(out)-i]
t0=22.0
for k in range(34):              # about two toots a second, then it stops
    toot(t0+k*0.5+rng.normal(0,0.01), f=1050+rng.normal(0,6), amp=0.012*(0.7+0.3*np.sin(k/5)))
out=hp(out,40); out/=np.abs(out).max()*1.12
fade=int(3*sr); out[-fade:]*=np.linspace(1,0,fade)
w.write('night.wav',sr,(out*32767).astype(np.int16))
