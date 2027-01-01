BL=fxs['blizz'];PW=fxs['plow'];ML=fxs['melt'];DI=fxs['dig'];HB=fxs['heart'];G=fxs['growl'];RO=fxs['roar'];HO=fxs['honk'];SQ=fxs['squeak'];CL=fxs['click'];BE=fxs['bell'];TY=fxs['typing'];SNF=fxs['sniff'];TO=fxs['toot'];WM=fxs['winmotor'];FLP=fxs['flap'];PI_=fxs['piano'];AW=fxs['aww'];LI=fxs['lift'];CO=fxs['coil'];GH=fxs['gashiss'];SP=fxs['sputter'];BU=fxs['bubbles'];CR=fxs['crash'];IC=fxs['icecrack']
tr=lambda x:x[max(0,int((peak(x)-.05)*sr)):]
CL=tr(CL);SQ=tr(SQ);BE=tr(BE);HO=tr(HO);RO=tr(RO);SNF=tr(SNF);SP=tr(SP);FLP=tr(FLP);TO=tr(TO)
at=lambda x,t,g:add(x,t-min(.12,peak(x)),g)
cut=lambda x,d,o=.12:(lambda y:(y.__setitem__(slice(-int(o*sr),None),y[-int(o*sr):]*np.linspace(1,0,int(o*sr))),y)[1])(x[:int(d*sr)].copy())
c=cue
def steps(a,b,d,g=.1):
    t=a
    while t<b: add(thud(),t,g);add(crunch()[:int(.16*sr)],t,g*.7);t+=d
dn=c("don't")-.04;dh=c('heavy pushing')-.07;sd=c('shut the')-.04
# wind everywhere outdoors, quieter inside, none in studios
bed(BL,0,c("do not")-.07,.2);bed(BL,c('do not'),c("that's doug")-.07,.15);bed(BL,c('and stick'),c('step two'),.05);bed(BL,c('inside the'),c('one stay')-.07,.08);bed(BL,c('one stay'),c('now this')-.07,.07);bed(BL,sd,c('and now')-.07,.12);bed(BL,c('and now'),dn,.1);bed(BL,c('so stay'),c('because',1),.07);bed(BL,c('because',1),D,.2)
# cold open
at(cut(G,.9),.0,.2);add(popS(210,.2),c('damn')-.03,.16);at(HO,c('car')+.02,.12);add(whoosh(.5,250,1600),c("you're stuck")+.05,.2);at(cut(RO,.9),c('blizzard')-.02,.2);add(thud(),c('blizzard')-.02,.3)
add(popS(420),c('not'),.3);add(buzz(),c('not')+.2,.12);add(whoosh(.7,300,2600),c('for')-.3,.2);at(cut(FLP,.9),c('help')+.0,.1);at(SQ,c('help')+.25,.06)
# steps
add(popS(),c('ten steps')-.02,.25);steps(c('ten steps')+.1,c('road is'),.3,.14);add(popS(260,.2),c('gone')-.02,.25)
add(popS(),c('twenty steps')-.02,.28);steps(c('twenty steps')+.1,c('your car'),.33,.14);add(whoosh(.5,300,3200),c('gone',1)-.5,.12);add(popS(230,.2),c('gone',1)+.35,.16)
add(popS(),c('thirty steps')-.02,.32);add(cut(DI,1.1),c('thirty steps')+.15,.12)
add(ding(1100),c('snowman')+.05,.1);add(boing(),c('directions')+.05,.14);add(popS(620),c('directions')+.1,.16)
# doug
add(ding(1320),c("that's doug")+.02,.16);at(BE,c('doug')-.0,.14);at(TO,c('no')+.1,.08);[add(popS(500+90*i),c('doug has')+.3+.15*i,.1) for i in range(3)]
# tease
at(PI_,c('and stick')+.1,.05);add(thud(),c('step two')-.02,.4);at(cut(G,.9),c('kill')-.03,.1);at(cut(GH,1.0),c('inside the')+.05,.05)
# gas station
at(AW,c('i get')+.05,.08);[add(ding(880+220*i),c('the gas')+.1+i*.1,.1) for i in range(4)];add(whoosh(.7,300,3000),c('there')+.15,.28)
at(SQ,c('so was')+.3,.05);add(whoosh(.9,200,1100),c('so was')+.15,.1);add(thud(),c('dumbass')-.02,.3);add(boing(),c('dumbass')+.45,.12)
# one
add(popS(),c('one stay')-.02,.25);add(whoosh(.35,300,2600),c('one stay')+.1,.16);add(thud(),c('one stay')+.66,.4);at(CL,c('one stay')+.68,.16)
[add(ding(f),c('call')+i*.1,.07) for i,f in enumerate((1210,1340,1480,1210))]
add(whoosh(.8,200,900),c('a car')+.05,.14);add(ding(1560),c('easier')-.02,.14);add(buzz(),c('idiot')+.02,.1);at(SQ,c('snowbank')+.15,.07)
# two
add(popS(),c('two before')-.02,.25);steps(c('two before')+.05,c('two before')+.75,.24,.1)
add(cut(DI,1.25),c('dig out'),.2);add(popS(620),c('exhaust')-.02,.18)
at(SP,c('if snow')+.1,.05);add(popS(200,.18),c('plugs')-.02,.35);at(SQ,c('plugs')+.25,.07)
add(cut(GH,1.5),c('carbon')+.05,.08);add(thud(),c('monoxide')-.02,.25);at(cut(G,.7),c('inside',1)+.1,.06)
at(cut(SNF,.5),c("can't",1)-.02,.07);at(TO,c('the hog')+.42,.15)
# three
add(popS(),c('three')-.02,.25);at(CL,c('run the')-.02,.16);add(cut(fxs['crackle'],1.2),c('run the')+.2,.04)
add(ding(1320),c('ten')-.02,.14);add(popS(560),c('hour')-.02,.16);at(cut(WM,.6),c('with a')+.1,.1);add(ding(1480),c('cracked'),.1)
add(ML,c('sorry')+.02,.16)
at(SQ,c('tie')+.1,.07);at(cut(FLP,.5),c('something')+.05,.06);add(ding(1320),c('antenna')+.12,.16);add(buzz(),c('not those')+.0,.12);at(cut(FLP,.9),c('those')-.05,.14);add(boing(),c('those')+.3,.1)
# 2027: creeping quiet, then the blast
at(TO,c('now this')+.2,.08);at(SQ,c('2027')+.3,.2);at(SQ,c('2027')+.78,.15);at(SQ,c('2027')+1.2,.18)
at(cut(RO,1.0),sd-.06,.15);add(thud(),sd-.05,.35);add(whoosh(.7,250,2800),sd-.2,.2);at(TO,c('door')+.45,.1)
# push
steps(c('and now')+.05,dn-.1,.26,.08);at(SQ,c('push')+.1,.05)
add(thud(),dn+.03,.35);add(buzz(),dn+.3,.14)
add(cut(HB,1.6),c('heavy pushing')+.05,.16);at(SQ,c('cold'),.06);add(thud(),c('heart attack')+.2,.1);at(TO,c('attack')+.38,.08)
# recap
for i,(w,k) in enumerate((('in',-1),('pipe',1),('heat',1),('window',1))): add(ding(1320+100*i),(c('stay in',1) +.35 if k<0 else c(w,k))+.1,.16)
add(popS(300,.12),c('clear the')+.12,.2)
at(HO,c('look',1)+.25,.06)
add(cut(PW,1.9,.5),c('here comes')-.1,.22);add(crunch(),c('plow')+.1,.14)
add(popS(420),c('not run')-.02,.25);[add(ding(900+140*i),c('run out')+.2+.1*i,.06) for i in range(4)];steps(c('run out')-.1,c('hug'),.25,.08)
at(AW,c('hug')+.1,.08);add(buzz(),c('the hog',1)+.15,.13);add(oink(),c('the hog',1)+.32,.12)
add(whoosh(.8,250,2200),c('because',1)+.02,.18);at(cut(G,.5,.2),D-.45,.12)
dip(c('2027')+.35,sd,.03);dip(dn-.02,dh)
