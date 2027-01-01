RA=fxs['vrattle'];VC=fxs['vcrash'];ST=fxs['strike'];SI=fxs['siren'];SW=fxs['saw'];CO=fxs['coil'];SQ=fxs['squeak'];CL=fxs['click'];DN=fxs['ding'];AW=fxs['aww'];PI_=fxs['piano'];CR=fxs['crash'];TR=fxs['tramp'];RO=fxs['roar'];TY=fxs['typing'];SN=fxs['snap'];HN=fxs['horn'];FR=fxs['fair'];SH_=fxs['shutter'];CB=fxs['mwbeep'];PN_=fxs['penguin'];BE=fxs['bell'];G=fxs['growl'];TO=fxs['toot'];WI=fxs['wire']
tr=lambda x:x[max(0,int((peak(x)-.05)*sr)):]
CL=tr(CL);SQ=tr(SQ);BE=tr(BE);SN=tr(SN);SH_=tr(SH_)
at=lambda x,t,g:add(x,t-min(.12,peak(x)),g)
cut=lambda x,d,o=.12:(lambda y:(y.__setitem__(slice(-int(o*sr),None),y[-int(o*sr):]*np.linspace(1,0,int(o*sr))),y)[1])(x[:int(d*sr)].copy())
c=cue;dc=c("don't")-.04;de=c('people get')-.07;cr=c('that bowling')-.66
def steps(a,b,d,g=.1):
    t=a
    while t<b: add(thud(),t,g);t+=d
# cold open
add(cut(RA,1.2),0,.2);at(cut(G,1.0),.0,.16);add(popS(210,.2),c('about')-.03,.15);add(whoosh(.5,250,1600),c('flatten')-.1,.2);at(SQ,c('your')+.02,.07);add(thud(),c('ass')-.03,.3)
add(popS(420),c('not'),.3);add(buzz(),c('not')+.18,.13);add(cut(RA,1.5),c('do not')+.05,.15);add(thud(),c('shake')-.02,.2);at(SQ,c('it')+.1,.1)
# vince
add(ding(1100),c('vince')-.02,.22);add(boing(),c('vince')+.18,.1);add(thud(),c('he weighs')-.12,.3);add(whoosh(.5,300,3200),c('he weighs')+.22,.24);add(popS(700,.2),c('thousand')-.02,.16);at(CB[:int(.4*sr)],c('pounds')+.1,.05)
at(SQ,c("topheavy")+.35,.09);add(boing(),c('topheavy')-.03,.12)
# rocks
add(popS(),c('rock him')-.02,.25);at(SQ,c('wobbles')+.05,.09);add(cut(RA,.6),c('once')+.35,.08)
add(popS(),c('rock him',1)-.02,.28);at(cut(WI,.8),c('twice')+.3,.06);at(SQ,c('leans')+.1,.11);add(cut(RA,.7),c('he leans')+.3,.09)
add(popS(),c('rock him',2)-.02,.32);add(whoosh(1.1,180,1100),c('three')+.1,.24);at(cut(G,.8),c('times')-.1,.12)
add(VC,cr-peak(VC)+.02,.85);add(thud(),cr,.6);add(crunch(),cr+.3,.15);add(ding(1560),c('that bowling')-.16,.1)
at(AW,c('wife')+.1,.12);at(PI_,c('had a')+.0,.05)
# news
add(ding(880),c('and this')+.05,.16);add(ding(1100),c('real'),.16);add(popS(620,.08),c('1978'),.18);add(popS(700,.08),c('1995'),.18)
at(SH_,c('falling')-.02,.25);at(SH_,c('machines')-.02,.25);add(thud(),c('37')-.02,.4)
add(crunch(),c('snacks')+.02,.2);add(buzz(),c('snacks')+.5,.14)
# tease
at(CL,c('and wait')+.5,.15);at(CL,c('and wait')+1.0,.15);add(popS(240,.15),c('second')-.02,.2)
at(cut(SI,1.3,.5),c('it needs')+.1,.15);add(cut(tr(ST),.55,.3),c('truck')+.2,.26)
# chips
at(SQ,c('i get')+.1,.03);at(CO,c('your chips')+.5,.09);add(ding(1320),c('right')-.02,.14);add(crunch(),c('there')+.25,.16)
add(cut(RA,1.7),c('but shaking')+.05,.14);steps(c('but shaking')+.1,c('chips',1)+.3,.28,.14);add(buzz(),c('chips',1)+.3,.14)
add(whoosh(.5,300,2600),c('it says')+.35,.14);at(CL,c('warning')-.02,.3);add(ding(1100),c('label')+.1,.14)
# one
add(popS(),c('one')-.02,.25);add(popS(300,.1),c('go')-.02,.2);steps(c('and step'),c('back')+.4,.2,.07);add(ding(1320),c('back')+.3,.14)
at(AW,c('this is not')+.1,.08);[add(ding(700+120*i),c('this is not')+.1+i*.33,.06) for i in range(4)];add(popS(520,.1),c('dance')+.1,.12)
# two
add(popS(),c('two find')-.02,.25);at(SQ,c('phone')-.0,.07);add(ding(1320),c('number')+.3,.12);add(popS(620),c('front')-.02,.2);add(whoosh(.3,300,3000),c('the side')-.1,.18);add(popS(760),c('side')+.02,.2)
at(AW,c('not your')+.1,.1);at(TO,c('vince',1)+.25,.1);add(boing(),c('your number')+.05,.1)
# three
add(popS(),c('three call')-.02,.25);[add(ding(f),c('call')+i*.1,.07) for i,f in enumerate((1210,1340,1480,1210))]
add(popS(560),c('say where')+.02,.2);add(popS(400),c('and what')+.05,.2);add(crunch(),c('ate')+.15,.15)
[add(ding(1320+150*i),c('money')+i*.1,.08) for i in range(4)];at(BE,c('back',1)+.05,.16)
# 2027
at(PI_,c('vince says')+.1,.05);at(cut(WI,1.2),c('vince says')+.6,.03);add(popS(300,.15),c("you'll"),.2);at(TO,c('2027')+.35,.1)
at(HN,c('it is')-.02,.06);at(FR[:int(1.8*sr)],c('it is')+.1,.06);add(thud(),c('2027',1)-.02,.3);at(TO,c('vince',3)+.25,.13)
# door
at(SQ,c('reaching')+.1,.08);add(cut(RA,.5),c('door')-.25,.07)
add(thud(),dc+.03,.35);add(buzz(),dc+.3,.14)
at(SQ,c('get stuck')+.15,.1);at(SQ,c('there',1)+.1,.1);add(cut(RA,.9),c('people get')+.4,.08)
at(cut(SI,.8),c('and firefighters')-.1,.07);add(cut(SW,1.6),c('and firefighters')+.35,.1);at(cut(G,.6),c('cut them'),.08)
at(FR[:int(1.7*sr)],c('congratulations')+.05,.07);at(BE,c('congratulations'),.12);steps(c('congratulations')+.2,c('so hands'),.39,.16);add(popS(520,.1),c('wearing')-.02,.16)
# recap
for i,(w,k) in enumerate((('off',0),('back',2),('call',1),('out',1))): add(ding(1320+100*i),c(w,k)+.1,.16)
steps(c('step back',1),c('step back',1)+.7,.16,.1)
at(PI_,c('and somebody')+.05,.06);at(AW,c("pin's")+.1,.07)
add(cut(RA,.7),c('oh no')-.05,.2);add(thud(),c('no')+.25,.2)
add(whoosh(.8,250,2200),c('because')+.02,.16);at(cut(G,.5,.2),D-.45,.12)
dip(cr-.02,c('that bowling')+.6);dip(dc-.02,de)
