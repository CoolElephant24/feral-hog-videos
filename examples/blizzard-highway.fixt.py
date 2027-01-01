# beat of silence before "Shut the door!", merge 911 and 2027
import json,numpy as np,soundfile as sf,shutil,os
if not os.path.exists('voice.raw2.wav'): shutil.copy('voice.wav','voice.raw2.wav');shutil.copy('timing.json','timing.raw2.json')
T=json.load(open('timing.raw2.json'));y,sr=sf.read('voice.raw2.wav');G=.62
W=T['words'];k=[i for i,w in enumerate(W) if w[0]=='Shut'][0];AT=W[k][1]-.06
i=int(AT*sr);n=int(.02*sr);a=y[:i].copy();a[-n:]*=np.linspace(1,0,n);b=y[i:].copy();b[:n//4]*=np.linspace(0,1,n//4)
sf.write('voice.wav',np.concatenate([a,np.zeros(int(G*sr)),b]),sr)
W=[[w,s+(G if j>=k else 0),min(e,AT) if j<k else e+G] for j,(w,s,e) in enumerate(W)]
# words whose start sits in a pause move to the end of that pause
z=np.concatenate([a,np.zeros(int(G*sr)),b]);h=int(.01*sr);r=20*np.log10(np.sqrt(((z/abs(z).max())[:len(z)//h*h].reshape(-1,h)**2).mean(1))+1e-9)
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
        if [w[0].lower().strip('.,!') for w in W[i:i+len(seq)]]==seq:
            t=W[i+len(seq)-1][0];p=''.join(c for c in t if c in '.,!');W[i:i+len(seq)]=[[new+p,W[i][1],W[i+len(seq)-1][2]]]
        i+=1
merge(['nine','one','one'],'911');merge(['twenty','twenty','seven'],'2027')
W=[[w,round(a,3),round(b,3)] for w,a,b in W];assert all(W[i][1]<W[i+1][1] for i in range(len(W)-1))
json.dump({'words':W,'dur':round(T['dur']+G,3)},open('timing.json','w'));print(T['dur']+G,AT,' '.join(f'{w}@{a:.2f}' for w,a,b in W))
