src=open('mix.py').read().split("x=v+fx+mus")[0];exec(src)
o=[]
for w,a,b in W:
    i,j=int(a*sr),int(max(b,a+.12)*sr);r=lambda z:20*np.log10(np.sqrt((z[i:j]**2).mean())+1e-6);d=r(v)-r(fx+mus)
    if d<5:o.append((w,round(a,1),round(d,1)))
print(o)
