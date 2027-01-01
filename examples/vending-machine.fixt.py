import json,numpy as np,soundfile as sf
T=json.load(open('timing.raw.json'));y,sr=sf.read('voice.raw.wav');AT=14.2;G=.56
i=int(AT*sr);n=int(.02*sr);a=y[:i].copy();a[-n:]*=np.linspace(1,0,n);b=y[i:].copy()
y=np.concatenate([a,np.zeros(int(G*sr)),b]);sf.write('voice.wav',y,sr)
W=[[w,s+(G if s>14.1 else 0),e+(G if e>14.3 else 0)] for w,s,e in T['words']]
fx={('He',5.68):.13,('he',9.63):.1,('he',11.62):.1,('That',14.74):.1,('Two.',40.1):.08,('Congratulations.',61.14):.08,('Your',29.32):.08}
for w in W:
    for (k,t),d in fx.items():
        if w[0]==k and abs(w[1]-t)<.05:w[1]+=d
W[0][1]=.02
def merge(seq,new):
    i=0
    while i<len(W):
        if [w[0].lower().strip('.,!') for w in W[i:i+len(seq)]]==seq:
            tail=W[i+len(seq)-1][0];p=''.join(c for c in tail if c in '.,!');W[i:i+len(seq)]=[[new+p,W[i][1],W[i+len(seq)-1][2]]]
        i+=1
merge(['nineteen','seventy','eight'],'1978');merge(['nineteen','ninety','five'],'1995');merge(['thirty','seven'],'37');merge(['twenty','twenty','seven'],'2027');merge(['top','heavy'],'top-heavy')
W=[[w,round(a,3),round(b,3)] for w,a,b in W]
json.dump({'words':W,'dur':round(T['dur']+G,3)},open('timing.json','w'));print(T['dur']+G,' '.join(f'{w}@{a:.2f}' for w,a,b in W))
assert all(W[i][1]<W[i+1][1] for i in range(len(W)-1))
