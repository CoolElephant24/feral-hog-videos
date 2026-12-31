FS=fxs['fwshow'];RO=fxs['rocket'];FU=fxs['fuse'];AW=fxs['aww'];DU=fxs['dunk'];HO=fxs['hose'];TO=fxs['toot'];EX=fxs['explode'];SPL=fxs['splash'];CL=fxs['click'];SQ=fxs['squeak'];AL=fxs['alarm'];PI_=fxs['piano'];SO=fxs['sonar'];TY=fxs['typing'];CR=fxs['crash'];HN=fxs['horn'];BU=fxs['bubbles'];CK_=fxs['crackle'];LA=fxs['chatter']
tr=lambda x:x[max(0,int((peak(x)-.05)*sr)):]
CL=tr(CL);SQ=tr(SQ);SPL=tr(SPL);DU=tr(DU)
at=lambda x,t,g:add(x,t-min(.12,peak(x)),g)
cut=lambda x,d,o=.12:(lambda y:(y.__setitem__(slice(-int(o*sr),None),y[-int(o*sr):]*np.linspace(1,0,int(o*sr))),y)[1])(x[:int(d*sr)].copy())
c=cue;dc=c("don't")-.04;de=c("it's not a")-.07
# far fireworks outside; indoors and in space nothing
bed(FS,0,c('his eyebrows')-.05,.13);bed(FS,c("so here's"),c("that's one")-.05,.12);bed(FS,c('and a familysize'),dc,.12) if 0 else bed(FS,c('and a family-size') if 0 else c('bag of')-.7,dc,.12);bed(FS,de,c("it's a rocket")-.05,.12);bed(FS,c('and never toss'),D,.12)
# cold open
at(AW,c('off')+.12,.2);add(popS(240,.16),c('yet')-.14,.24);add(ding(1320),c('yet')+.4,.14)
add(popS(380),c('not'),.32);[at(SQ,c('walk')+i*.42,.06) for i in range(3)];add(buzz(),c('it')+.22,.14)
at(PI_,c('i know')+.1,.07);add(ding(1100),c('midnight')+.02,.22);add(ding(880),c('midnight')+.25,.14)
at(TO,c('watching')+.35,.2);add(whoosh(1.0,250,1500),c('big finale')+.1,.14)
at(cut(FU,1.1),c('just')+.1,.16);add(popS(120,.22),c('burped')-.12,.34);add(boing(),c('burped')+.3,.14);add(crunch(),c('burped')+.5,.1)
add(whoosh(.7,1800,250),c('so you')+.15,.2)
at(cut(FU,2.4),c('but the')+.05,.11);at(SQ,c('where')+.1,.07);add(popS(700,.08),c('it',1)+.02,.2)
at(SO,c("it's not dead")+.1,.1);add(buzz(),c('dead')+.2,.15)
for i in range(7): add(popS(700+90*i,.05),c("it's loading")+.08+i*.11,.15)
h=c('and now your')-.07+.62
at(cut(FU,.6),h-.6,.14);at(cut(EX,.5,.35),h,.24);add(thud(),h,.26);add(whoosh(1.0,300,2800),c('launch')-.05,.13);at(cut(RO,3.0),c('launch')-.05,.07);at(EX,c('pad')+.3,.16);at(CK_,c('launch')+.75,.14)
# Rick
at(TO,c('uncle')+.1,.14);add(boing(),c('rick')+.35,.13);add(whoosh(.4,300,1400),c('he took')-.02,.14);at(SQ,c('one tiny')+.05,.07)
h=c('peek')+.16-.07+.02
at(cut(EX,.4,.3),h,.17);add(thud(),h,.2);add(boing(),c('year')+.3,.12)
at(SO,c('his eyebrows')+.15,.22);at(SO,c('orbit')+.0,.13);at(cut(fxs['mwbeep'],.4),c('still in')+.0,.05);add(crunch(),c('orbit')+.35,.12)
add(ding(1320),c("so here's")+.05,.16)
# steps
add(popS(),c('one back')-.02,.25);add(whoosh(.4,300,2000),c('back')+.02,.2);at(AL,c('up')+.3,.05)
for i in range(6): add(thud(),c('everybody')+i*.14,.13)
add(ding(1320),c('kids')+.12,.2);at(TO,c('kids')+.28,.11);add(ding(1420),c('dogs')+.05,.2);[add(popS(900,.05),c('dogs')+.1+i*.1,.09) for i in range(3)]
at(SQ,c('especially')+.1,.13);at(SQ,c('especially')+.42,.11);add(ding(1520),c('rick',1)+.08,.22)
[add(popS(500+60*(i%2),.05),c('the hog')+.05+i*.13,.12) for i in range(7)];add(boing(),c('left')+.12,.14)
add(crunch(),c('trust')+.32,.18);add(oink(),c('the hog',1)+.38,.12)
add(popS(),c('two wait')-.02,.25);[at(CL,c('two wait')+.25+i*.3,.22) for i in range(8)]
add(popS(300,.1),c('not two')+.1,.22);add(buzz(),c('two',1)+.2,.16);add(thud(),c('twenty',1)-.1,.26);add(ding(1320),c('twenty',1)+.4,.2)
at(cut(LA,.9),c("that's one")+.05,.1)
def laugh():
    o=np.zeros(int(1.2*sr))
    for k in range(26):
        f=180+rng.random()*260;p=rng.random()*.12
        for j in range(5):
            i=int((p+j*.19)*sr);n=int(.12*sr);t=np.arange(n)/sr;s=np.sign(np.sin(2*np.pi*f*(1+.15*np.exp(-t*20))*t))*np.sin(np.pi*t/.12)**2*(1-j*.13);o[i:i+n]+=s[:max(0,len(o)-i)]
    return norm(bp(o,500,2200))
add(laugh(),c("that's one")+.02,.13)
[add(crunch(),c('bag of')-.55+i*.42,.17) for i in range(4)];add(oink(),c('chips')+.45,.1)
add(popS(),c('three')-.02,.25);at(SQ,c('three')+.4,.1);at(cut(HO,.7),c('it',2)-.08,.16)
at(cut(HO,.95),c('hose')-.06,.2);at(DU,c('dunk')+.23,.28);at(SPL,c('dunk')+.23,.14);bed(BU,c('and leave'),c('and do not'),.06)
add(ding(660),c('there')-.1,.14);add(ding(990),c('overnight')+.12,.16)
[at(SQ,c('and do not')+.05+i*.42,.08) for i in range(3)];add(buzz(),c('again')+.42,.13);at(cut(FU,.9),c('it',6)-.0,.06)
# don't
at(cut(TO,.8),c('birthday')-.05,.13);add(boing(),c('candle')+.1,.12);add(popS(240,.16),c('rick',2)+.02,.2)
at(PI_,c("it's a rocket")+.05,.07);
add(whoosh(.5,300,1400),c('never toss')+.05,.16);at(CR,c('trash')+.14,.13);at(cut(FU,.9),c('dry')+.15,.11);add(buzz(),c('dry')+.42,.15);[add(thud(),c('dry')+.3+i*.13,.16) for i in range(4)]
at(cut(AL,1.9,.3),c('unless')+.1,.1);at(HN,c('unless')+.25,.05);[add(popS(440+110*i,.09),c('unless')+.1+i*.12,.2) for i in range(3)]
add(ding(1320),c('back',1)+.05,.24);[at(CL,c('wait twenty',1)+.1+i*.22,.2) for i in range(3)];add(ding(1420),c('twenty',2)+.1,.24)
at(cut(HO,1.0),c('soak')-.02,.08);add(ding(1520),c('good')-.02,.24)
[at(CL,c('and never ever')+.12+i*.09,.26) for i in range(5)];add(boing(),c('never',1)+.35,.1)
at(SPL,c('ever relight')+.1,.16);add(crunch(),c('relight')+.25,.14);add(ding(1620),c('it',9)-.05,.26)
add(whoosh(.8,250,2400),c('because')+.05,.16)
dip(dc-.02,de)
