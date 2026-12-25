# "Frost-Exploding Trees Moon", version 2. After C.S.'s listen ("at one point I thought you were
# simulating a fire crackling") and after finding the saw-whet owl was out of season.
# Changes: the cracks have body (see crack2.py), and the owl is now a pair of great horned owls,
# who do hoot in early winter (courtship and territory) and are Alberta's provincial bird. Pattern:
# a long hoot then a few short ones; the female answers, higher and raspier. Pitches (~300 Hz male,
# ~400 Hz female) are my assumption, not checked. Lantern, 2026-12-24.
import numpy as np, scipy.io.wavfile as w
from scipy.signal import butter, lfilter, fftconvolve
sr=44100; T=70; rng=np.random.default_rng(2412)
def lp(x,f): b,a=butter(2,f/(sr/2)); return lfilter(b,a,x)
def hp(x,f): b,a=butter(2,f/(sr/2),'high'); return lfilter(b,a,x)
out=np.zeros(sr*T)
out+=lp(rng.standard_normal(len(out)),700)*0.003*(1+0.4*np.sin(2*np.pi*np.arange(len(out))/sr/19))
n=int(4*sr); t=np.arange(n)/sr
ir=rng.standard_normal(n)*np.exp(-t/0.9); ir=lp(ir,1800); ir/=np.sqrt((ir**2).sum())*6
def place(x,at,wetgain=0.6):
    y=np.pad(x,(0,n)); y=y+np.pad(fftconvolve(x,ir),(0,1))[:len(y)]*wetgain
    i=int(at*sr); m=min(len(y),len(out)-i); out[i:i+m]+=y[:m]
def damped(f,tau,dur,amp):
    tt=np.arange(int(dur*sr))/sr; return amp*np.sin(2*np.pi*f*tt)*np.exp(-tt/tau)
def crack(at,dist):
    dur=1.2; L=int(dur*sr); x=np.zeros(L)
    s=rng.standard_normal(int(0.02*sr))*np.exp(-np.arange(int(0.02*sr))/(0.003*sr)); x[:len(s)]+=s*0.9
    x+=damped(rng.uniform(55,90),0.18,dur,0.8)
    for f,tau,a in [(190,0.12,0.25),(310,0.09,0.18),(470,0.06,0.12),(690,0.04,0.08)]:
        x+=damped(f*rng.uniform(0.95,1.05),tau,dur,a)
    x=lp(x,8000/(1+dist))/(1+dist)**1.1
    for d,g in [(0.42,0.25),(0.9,0.12)]:
        k=int(d*sr); e=np.zeros(len(x)+k); e[k:]=lp(x,1200)*g; x=np.pad(x,(0,k))+e
    place(x,at,0.5+0.5*dist)
def hoot(at,f,dur,amp,rasp=0.0):
    m=int(dur*sr); tt=np.arange(m)/sr; env=np.sin(np.pi*tt/dur)**1.5
    x=(np.sin(2*np.pi*f*tt)+0.3*np.sin(4*np.pi*f*tt)+0.1*np.sin(6*np.pi*f*tt))*env
    if rasp: x+=lp(rng.standard_normal(m),2*f)*env*rasp
    place(lp(x,1200)*amp,at,1.2)
def male(at,amp=0.05):   # hooo, hoo-hoo, hoo
    for dt,d in [(0,0.7),(0.95,0.25),(1.3,0.25),(1.75,0.45)]: hoot(at+dt,305+rng.normal(0,2),d,amp)
def female(at,amp=0.035):
    for dt,d in [(0,0.35),(0.45,0.3),(0.85,0.3),(1.25,0.5)]: hoot(at+dt,400+rng.normal(0,3),d,amp,rasp=0.6)
for at,dist in [(5.0,0.3),(16.5,3),(27.0,1.2),(44.0,5),(46.5,0.6),(61.0,2)]: crack(at,dist)
for k,at in enumerate([10,19.5,30.5,37,52]): male(at, 0.05*(1-0.1*k))
for at in [13.0,23.0,40.0]: female(at)
out=hp(out,30); out/=np.abs(out).max()*1.1
fade=int(4*sr); out[-fade:]*=np.linspace(1,0,fade)
w.write('night2.wav',sr,(out*32767).astype(np.int16))
