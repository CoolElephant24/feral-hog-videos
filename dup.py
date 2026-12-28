import cv2,sys,numpy as np
c=cv2.VideoCapture(sys.argv[1]);p=None;d=[];i=0;keep=[]
while 1:
    ok,f=c.read()
    if not ok:break
    if i%27==5: keep.append(cv2.resize(f,(180,320),interpolation=cv2.INTER_AREA))
    g=cv2.cvtColor(cv2.resize(f,(90,160)),cv2.COLOR_BGR2GRAY).astype(int)
    if p is not None:d.append(abs(g-p).mean())
    p=g;i+=1
d=np.array(d);print(i,'dups at',[k+1 for k in np.where(d<.02)[0]],'median',np.median(d).round(2),'jumps',[(k+1,int(v)) for k,v in enumerate(d) if v>55])
while len(keep)%12: keep.append(np.zeros((320,180,3),np.uint8))
R=[np.hstack(keep[k:k+12]) for k in range(0,len(keep),12)]
cv2.imwrite('f0.jpg',np.vstack(R[:3]));cv2.imwrite('f1.jpg',np.vstack(R[3:]))
