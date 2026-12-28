"""align.json + voice.ogg -> voice.wav + timing.json. Drops [acting tags], trims silences to hit a target length."""
import json,subprocess,numpy as np,soundfile as sf,re,sys
D='e/';TARGET=float(sys.argv[1]) if len(sys.argv)>1 else 65;sr=48000
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',D+'voice.ogg','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32)
a=json.load(open(D+'align.json'));W=[];w='';tag=False
for c,s,e in zip(a['characters'],a['character_start_times_seconds'],a['character_end_times_seconds']):
    if c=='[':tag=True;continue
    if c==']':tag=False;continue
    if tag:continue
    if c.isspace():
        if w:W.append([w,st,en]);w=''
        continue
    if not w:st=s
    w+=c;en=e
if w:W.append([w,st,en])
h=480;n=len(x)//h;r=np.sqrt((x[:n*h].reshape(n,h)**2).mean(1));q=20*np.log10(r/r.max()+1e-9)<-34
runs=[];i=0
while i<n:
    if q[i]:
        j=i
        while j<n and q[j]:j+=1
        runs.append((i*h/sr,j*h/sr));i=j
    else:i+=1
def cuts(k):
    out=[]
    for a0,b0 in runs:
        kk=k if a0>.01 else .02
        if b0-a0>kk and b0<n*h/sr-.02:out.append((a0+kk*.45,b0-kk*.55))
    return out
lo,hi=.05,1.2
for _ in range(30):
    k=(lo+hi)/2;L=W[-1][2]-sum(b-a for a,b in cuts(k))
    if L<TARGET:lo=k
    else:hi=k
k=max(k,.12);C=cuts(k);f=int(.006*sr);out=[];p=0
for a0,b0 in C:
    s=x[p:int(a0*sr)].copy()
    if len(s)>f:s[-f:]*=np.linspace(1,0,f)
    if p and len(s)>f:s[:f]*=np.linspace(0,1,f)
    out.append(s);p=int(b0*sr)
s=x[p:].copy();s[:f]*=np.linspace(0,1,f);out.append(s);y=np.concatenate(out)
m=lambda t:t-sum(min(max(t-a0,0),b0-a0) for a0,b0 in C)
W=[[w,round(m(s),3),round(m(e),3)] for w,s,e in W];y=y[:int((W[-1][2]+.03)*sr)]
sf.write('voice.wav',y,sr);json.dump({'words':W,'dur':round(len(y)/sr,3)},open('timing.json','w'))
print('raw',round(len(x)/sr,1),'gap',round(k,2),'final',round(len(y)/sr,2));print(' '.join(f'{w}@{s:.1f}' for w,s,_ in W))
# ---- snap word starts to real speech onsets: DP-match pauses in the audio to gaps between words, then warp linearly
h=int(.01*sr);n=len(y)//h;r=np.sqrt((y[:n*h].reshape(n,h)**2).mean(1));r=np.convolve(r,np.ones(3)/3,'same');q=20*np.log10(r/r.max()+1e-9)<-32
G=[];i=0
while i<n:
    if q[i]:
        j=i
        while j<n and q[j]:j+=1
        if j-i>=11 and i>3 and j<n-3:G.append((i*h/sr,j*h/sr))
        i=j
    else:i+=1
N=len(W);K=len(G);INF=1e9
pun=[False]+[bool(re.search(r'[.,!?:]$',W[i-1][0])) for i in range(1,N)]
def cost(k,i):
    d=abs(W[i][1]-G[k][1]);L=G[k][1]-G[k][0]
    return d*3+(0 if pun[i] else .5+L*3)
C2=np.full((K+1,N+1),INF);P=np.zeros((K+1,N+1),int);C2[0,:]=0
for k in range(1,K+1):
    sk=C2[k-1]+(.35+(G[k-1][1]-G[k-1][0])*4)   # leave this pause unmatched
    for i in range(1,N+1):
        a=C2[k,i-1];b=sk[i];c=C2[k-1,i-1]+(cost(k-1,i-1) if i>1 else INF)
        m_=min(a,b,c);C2[k,i]=m_;P[k,i]=0 if m_==a else 1 if m_==b else 2
A=[(W[0][1],max(0,W[0][1]))];i,k=N,K;an=[]
while k>0 and i>0:
    if P[k,i]==0:i-=1
    elif P[k,i]==1:k-=1
    else:an.append((i-1,k-1));i-=1;k-=1
an=an[::-1]
xs=[0];ys=[0]
for i,k in an:
    for a,b in((W[i-1][2],G[k][0]),(W[i][1],G[k][1])):
        if a>xs[-1]+.005 and b>ys[-1]:xs.append(a);ys.append(b)
xs.append(W[-1][2]);ys.append(W[-1][2])
f2=lambda t:float(np.interp(t,xs,ys))
sh=[(W[i][0],round(f2(W[i][1])-W[i][1],2)) for i in range(N) if abs(f2(W[i][1])-W[i][1])>.12]
W=[[w,round(f2(s),3),round(f2(e),3)] for w,s,e in W]
json.dump({'words':W,'dur':round(len(y)/sr,3)},open('timing.json','w'))
print('pauses',K,'matched',len(an),'moved',sh);print(' '.join(f'{w}@{s:.2f}' for w,s,_ in W))
