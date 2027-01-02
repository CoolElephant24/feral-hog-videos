# beats of silence before given words (word index by phrase), words that start in a pause move to its end, merge 2027
import json,numpy as np,soundfile as sf,shutil,os
if not os.path.exists('voice.raw2.wav'): shutil.copy('voice.wav','voice.raw2.wav');shutil.copy('timing.json','timing.raw2.json')
T=json.load(open('timing.raw2.json'));y,sr=sf.read('voice.raw2.wav');W=T['words']
n=[w[0].lower().strip('.,!?:') for w in W]
def ix(p):
    p=p.split();return next(i for i in range(len(n)) if n[i:i+len(p)]==p)
GAPS=[('and step two',.85),('one guy did',.3),('kevin lives',.25)]
cuts=sorted((W[ix(p)][1]-.05,g,ix(p)) for p,g in GAPS);out=[];p=0;f=int(.02*sr)
for at,g,k in cuts:
    i=int(at*sr);a=y[p:i].copy();a[-f:]*=np.linspace(1,0,f);out+=[a,np.zeros(int(g*sr))];p=i
out.append(y[p:]);z=np.concatenate(out);sf.write('voice.wav',z,sr)
W=[[w,s+sum(g for a,g,k in cuts if j>=k),min(e,next((a for a,g,k in cuts if j==k-1),e))+sum(g for a,g,k in cuts if j>=k)] for j,(w,s,e) in enumerate(W)]
h=int(.01*sr);r=20*np.log10(np.sqrt(((z/abs(z).max())[:len(z)//h*h].reshape(-1,h)**2).mean(1))+1e-9)
R=[];i0=0
while i0<len(r):
    if r[i0]<-40:
        j0=i0
        while j0<len(r) and r[j0]<-40:j0+=1
        if j0-i0>=9:R.append((i0/100,j0/100))
        i0=j0
    else:i0+=1
for j in range(1,len(W)):
    for p,q in R:
        if p-.03<=W[j][1]<q-.02 and (j+1==len(W) or W[j+1][1]>q+.03):W[j][1]=q
def merge(seq,new):
    i=0
    while i<len(W):
        if [w[0].lower().strip('.,!:') for w in W[i:i+len(seq)]]==seq:
            t=W[i+len(seq)-1][0];p=''.join(c for c in t if c in '.,!:');W[i:i+len(seq)]=[[new+p,W[i][1],W[i+len(seq)-1][2]]]
        i+=1
merge(['twenty','twenty','seven'],'2027');merge(['nine','one','one'],'911')
W=[[w,round(a,3),round(b,3)] for w,a,b in W];assert all(W[i][1]<W[i+1][1] for i in range(len(W)-1))
D=round(T['dur']+sum(g for _,g in GAPS),3)
json.dump({'words':W,'dur':D},open('timing.json','w'));print(D,' '.join(f'{w}@{a:.2f}' for w,a,b in W))
