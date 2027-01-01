"""After align.py: put the aligned starts into timing.json, trim the tail, strip quotes."""
import json,soundfile as sf,sys
T=json.load(open('timing.json'));S=json.load(open('align2.json'));W=[]
for i,((w,a,b),(x,s,e)) in enumerate(zip(T['words'],S)):
    s=max(.02,s+.01);e=max(e,s+.08)
    if W and s<=W[-1][1]:s=W[-1][1]+.05
    W.append([w.replace('"',''),round(s,3),round(e,3)])
end=min(T['dur'],float(sys.argv[1]) if len(sys.argv)>1 else W[-1][2]+.1)
y,sr=sf.read('voice.wav');y=y[:int(end*sr)];n=int(.03*sr);y[-n:]*=[1-i/n for i in range(n)];sf.write('voice.wav',y,sr)
json.dump({'words':W,'dur':round(end,3)},open('timing.json','w'));print(end,W[-1])
