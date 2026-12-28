import cv2,glob,numpy as np,sys
f=sorted(glob.glob('st/*.jpg')); n=int(sys.argv[1]) if len(sys.argv)>1 else 14; c=n//2
import os
for q in glob.glob('sh*.jpg'): os.remove(q)
for p in range(0,len(f),n):
    ims=[]
    for x in f[p:p+n]:
        i=cv2.resize(cv2.imread(x),(270,480),interpolation=cv2.INTER_AREA); cv2.putText(i,x[3:6],(6,24),0,.7,(0,0,255),2); ims.append(i)
    while len(ims)<n: ims.append(np.zeros((480,270,3),np.uint8))
    cv2.imwrite(f'sh{p//n}.jpg',np.vstack([np.hstack(ims[:c]),np.hstack(ims[c:])]))
