"""Reusable mixer. cues.py (per video) adds effects with add(sound,time,gain), loops with bed(sound,a,b,vol), and music dips with dip(a,b,vol)."""
import json,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
sr=48000
def rd(f,ch=1): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
T=json.load(open('timing.json'));W=T['words'];D=T['dur'];FR=int(D*30);N=int(FR/30*sr)
nw=[''.join(c for c in w[0].lower() if c.isalnum() or c in"' ") for w in W]
def cue(ph,k=0):
    p=ph.split()
    for i in range(len(nw)):
        if nw[i:i+len(p)]==p:
            if k==0: return W[i][1]
            k-=1
    raise Exception(ph)
v=rd('voice.wav')[:N];v=np.pad(v,(0,N-len(v)))
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
sosh=butter(2,85,'high',fs=sr,output='sos');v=sosfilt(sosh,v);v/=np.abs(v).max();
# compress
def comp(x,th=.16,r=3.2):
    e=np.sqrt(np.convolve(x**2,np.ones(960)/960,'same'))+1e-6;g=np.where(e>th,(e/th)**(1/r-1),1);return x*g
# lift quietly acted phrases (up to +9 dB) so effects can't bury them
def level(x,tgt=.16,mx=2.8):
    w=int(.45*sr);e=np.sqrt(np.convolve(x**2,np.hanning(w)/np.hanning(w).sum(),'same'))+1e-5;g=np.clip((tgt/e)**.75,.8,mx);g=np.where(e<.012,1,g);k=int(.12*sr);return x*np.convolve(g,np.ones(k)/k,'same')
v=level(v);v/=np.abs(v).max();v=comp(v);v=v/np.abs(v).max()*.82
rng=np.random.default_rng(3)
fx=np.zeros(N)
def add(x,t,g=1):
    i=int(t*sr)
    if i<0: x=x[-i:];i=0
    x=x[:max(0,N-i)];fx[i:i+len(x)]+=x*g
def norm(x): return x/(np.abs(x).max()+1e-9)
def whoosh(d=.34,lo=300,hi=3200):
    n=int(d*sr);t=np.linspace(0,1,n);x=rng.standard_normal(n);o=np.zeros(n);K=14
    for k in range(K):
        a,b=int(k*n/K),int((k+1)*n/K);c=lo*(hi/lo)**np.sin(np.pi*(k+.5)/K);o+=bp(x,c*.7,min(c*1.5,20000))*np.exp(-((t-(k+.5)/K)*K*.8)**2)
    return norm(o*np.sin(np.pi*t)**1.6)
def popS(f=520,d=.09): 
    t=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*(f*t+900*t*t*3))*np.exp(-t*38)
def boing(): 
    t=np.arange(int(.45*sr))/sr;return np.sin(2*np.pi*(180*t+22*np.sin(2*np.pi*9*t)*np.exp(-3*t)/9*4))*np.exp(-t*7)
def thud():
    t=np.arange(int(.35*sr))/sr;return np.sin(2*np.pi*(70*t+30*(1-np.exp(-t*30))/30))*np.exp(-t*14)
def oink():
    o=[]
    for f,d in((150,.13),(0,.04),(125,.17)):
        t=np.arange(int(d*sr))/sr
        if f==0:o.append(np.zeros(len(t)));continue
        s=np.sign(np.sin(2*np.pi*f*t*(1+.25*t/d)))*.5+rng.standard_normal(len(t))*.55;s*=(.6+.4*np.sign(np.sin(2*np.pi*38*t)));o.append(bp(s,350,1500)*np.sin(np.pi*t/d)**.5)
    return norm(np.concatenate(o))
def crunch():
    n=int(.4*sr);x=np.zeros(n)
    for k in range(16):
        i=int(rng.random()**1.2*n*.8);m=int(.02*sr);x[i:i+m]+=(rng.standard_normal(m)*np.exp(-np.arange(m)/220))[:n-i]
    return norm(bp(x,1500,9000))

import os
fxs={f[:-4]:norm(rd('sfx/'+f)) for f in os.listdir('sfx') if f.endswith('.ogg') and f!='music.ogg'}
def peak(x): return np.argmax(np.abs(x))/sr
beds=[];dips=[]
def bed(x,a,b,vol): beds.append((x,a,b,vol))
def dip(a,b,vol=0.): dips.append((a,b,vol))
def ding(f=1320):
    t=np.arange(int(.5*sr))/sr;return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.01*t))*np.exp(-t*8)*.6
def buzz():
    t=np.arange(int(.32*sr))/sr;return np.sign(np.sin(2*np.pi*150*t))*.35*np.minimum(1,(.32-t)*30)*np.minimum(1,t*80)
shots=json.load(open('shots.json'))
for a,ty,d in shots:
    if ty=='whip': add(whoosh(),a-.17,.16)
exec(open('cues.py').read())
for x,a,b,vol in beds:
    L=len(x);f=int(.2*sr);y=x.copy();y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f);c=np.zeros(N);p=0
    while p<N:
        m=min(L,N-p);c[p:p+m]+=y[:m];p+=L-f
    g=np.zeros(N);g[int(a*sr):int(b*sr)]=vol;g=np.convolve(g,np.ones(2400)/2400,'same');fx+=c*g
mu=norm(rd('sfx/music.ogg'));mu=np.pad(mu,(0,max(0,N-len(mu))))[:N]
e=np.sqrt(np.convolve(v**2,np.ones(4800)/4800,'same'));duck=1-.5*np.clip(e/.12,0,1);duck=np.convolve(duck,np.ones(7200)/7200,'same')
mg=np.full(N,.26)
for a,b,vol in dips: mg[int(a*sr):int(b*sr)]=vol
mg=np.convolve(mg,np.ones(1200)/1200,'same');mus=mu*mg*duck
f=int(.03*sr);mus[-f:]*=np.linspace(1,0,f);fx[-f:]*=np.linspace(1,0,f);mus[:f]*=np.linspace(0,1,f)
fx*=np.clip(1-.5*np.convolve(np.clip(e/.1,0,1),np.ones(2400)/2400,'same'),.5,1)  # effects dip under the voice
x=v+fx+mus;x=np.tanh(x*1.15)/np.tanh(1.15);sf.write('mix.wav',np.stack([x,x],1).astype(np.float32),sr,subtype='PCM_16')
print('mixed',round(N/sr,2),{k:(round(len(x)/sr,2),round(peak(x),2)) for k,x in fxs.items()})
