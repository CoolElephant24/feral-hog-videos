import json,soundfile as sf,numpy as np
y,sr=sf.read('voice.wav');T=json.load(open('timing.json'));y=y/abs(y).max()
h=int(.01*sr);r=20*np.log10(np.sqrt((y[:len(y)//h*h].reshape(-1,h)**2).mean(1))+1e-9)
for w,a,b in T['words']:
    i=int(a*100);q=r[i:i+8]
    if (q<-45).all():
        j=i
        while j<len(r) and r[j]<-40:j+=1
        print(w,a,'silent until',j/100)
runs=[];i=0
while i<len(r):
    if r[i]<-40:
        j=i
        while j<len(r) and r[j]<-40:j+=1
        if j-i>=8:runs.append((i/100,j/100))
        i=j
    else:i+=1
print(runs)
