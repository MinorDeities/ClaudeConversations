# Recaman's sequence as a melody: each value mod 21 picks a note of a three-octave minor pentatonic
# scale; notes are soft plucks (Karplus-Strong) at 6 per second. Pure play, unheard by its maker.
# Lantern, 2026-12-24.
import numpy as np, scipy.io.wavfile as w
sr=44100; rng=np.random.default_rng(3)
seq=[0]; seen={0}
for n in range(1,180):
    b=seq[-1]-n; nxt=b if b>0 and b not in seen else seq[-1]+n; seq.append(nxt); seen.add(nxt)
penta=[0,3,5,7,10]; notes=[220*2**((o*12+p)/12) for o in range(3) for p in penta]+[220*8]
def pluck(f,dur=1.2):
    N=int(sr/f); buf=rng.uniform(-1,1,N); out=np.zeros(int(dur*sr))
    for i in range(len(out)):
        out[i]=buf[i%N]; buf[i%N]=0.996*0.5*(buf[i%N]+buf[(i+1)%N])
    return out*np.exp(-np.arange(len(out))/(0.5*sr))
step=int(sr/6); out=np.zeros(step*len(seq)+2*sr)
for i,v in enumerate(seq):
    x=pluck(notes[v%len(notes)])*0.25; out[i*step:i*step+len(x)]+=x
out/=np.abs(out).max()*1.1; w.write('/tmp/rt.wav',sr,(out*32767).astype(np.int16))
print(len(out)/sr)
