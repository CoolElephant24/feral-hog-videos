G=fxs['growl'];PT=fxs['pots'];ZP=fxs['zip'];BD=fxs['birds'];RP=fxs['rip'];CL=fxs['click'];SQ=fxs['squeak'];PI_=fxs['piano'];CR=fxs['crash'];DN=fxs['ding'];GH=fxs['gashiss'];AW=fxs['aww'];TO=fxs['toot'];TY=fxs['typing'];GU=fxs['gulls'];BE=fxs['bell'];SN=fxs['snap'];FL=fxs['flap'];HN=fxs['horn'];TR=fxs['tramp']
tr=lambda x:x[max(0,int((peak(x)-.05)*sr)):]
CL=tr(CL);SQ=tr(SQ);BE=tr(BE);SN=tr(SN)
at=lambda x,t,g:add(x,t-min(.12,peak(x)),g)
cut=lambda x,d,o=.12:(lambda y:(y.__setitem__(slice(-int(o*sr),None),y[-int(o*sr):]*np.linspace(1,0,int(o*sr))),y)[1])(x[:int(d*sr)].copy())
c=cue;dc=c("don't")-.04;de=c('do not play')-.07
def steps(a,b,d,g=.1):
    t=a
    while t<b: add(thud(),t,g);t+=d
# forest outside only
for a,b in((0,c("she's fluffy")),(c('fluffy does'),c("you're fast")-.05),(c('minus'),c('low and')-.05),(c('hey brenda'),dc),(de,c('if a black')),(c('and why'),c('you took')),(c('food goes'),c('and go find'))): bed(BD,a,b,.075)
# cold open
at(G,.0,.24);at(cut(RP,.9),.02,.12);add(thud(),.02,.25);add(crunch(),c('your')+.1,.12);add(popS(200,.15),c('in your')-.03,.16)
add(boing(),c('tent')+.05,.15);add(popS(420),c('not'),.3);steps(c('do not'),c("that's brenda")-.1,.16,.16);at(G,c('run')+.3,.2);add(buzz(),c('run')+.1,.14)
add(ding(1100),c('brenda')-.05,.2);add(popS(620,.08),c('a black')+.05,.18)
at(CL,c("and she's not")+.2,.2);add(buzz(),c("she's not")+.35,.13);add(popS(300,.1),c("fat"),.16)
add(whoosh(.5,500,5000),c("she's fluffy")-.05,.2);[add(ding(1500+220*i),c("she's fluffy")+.08+i*.11,.06) for i in range(5)];at(AW,c('fluffy')+.1,.12)
steps(c('fluffy does'),c('you pulled')-.1,.15,.09);at(DN,c('thirty')+.05,.18);add(whoosh(.9,200,1800),c('fluffy does')+.3,.14)
at(SQ,c('pulled'),.08);at(SN,c('hamstring')+.15,.3);add(boing(),c('sitting')-.05,.16);at(TO,c('down')+.28,.14)
steps(c('run and'),c("you're fast")-.1,.17,.12);at(BE,c("you're fast")+.02,.24);add(popS(),c('food'),.2);at(cut(TO,.35),c('food')+.25,.08)
at(SQ,c('minus')+.1,.07);at(SQ,c('minus')+.5,.07);at(PI_,c('i know')+.02,.07)
add(whoosh(.45,300,2600),c('your pants')+.3,.25);steps(c('your pants')+.4,c('without')+.1,.1,.08);add(popS(300,.12),c('your pants')+.3,.2)
add(thud(),c('but stay')+.02,.22);add(ding(880),c('stay')+.2,.13)
[at(CL,c('in thirty')+i*.2,.2) for i in range(7)];add(ding(1560),c('something')+.1,.2);at(fxs['sputter'],c('dumber')+.1,.08);at(cut(fxs['zap'],.4),c('dumber')+.02,.13)
# one
add(popS(),c('one stick')-.02,.25);steps(c('one stick')+.15,c('together'),.12,.1);add(whoosh(.4,300,2200),c('look big')-.02,.2);add(ding(1320),c('big')+.1,.16)
steps(c('and talk'),c('low and')-.2,.13,.05);add(popS(200,.2),c('low and')+.02,.2);at(CL,c('low and')-.05,.16)
add(popS(700,.08),c('hey brenda')+.05,.14);at(ZP,c('love what')-.05,.2);add(ding(1100),c('tent',1)+.05,.16);add(crunch(),c('tent',1)+.3,.13)
# two
add(popS(),c('two back')-.02,.25);[at(SQ,c('back away')+.1+i*.45,.06) for i in range(3)]
at(cut(fxs['zap'],.7),c('facing')+.05,.09);at(G,c('and never')-.15,.1);add(buzz(),c('never')+.2,.14);add(ding(1320),c('block')+.42,.22);steps(c('block')+.25,c('way')+.2,.17,.1)
at(SQ,c('nobody')+.1,.12);add(popS(860,.07),c('nobody')+.3,.15);at(AW,c('clingy'),.08)
# three
add(popS(),c('three once')-.02,.25);steps(c('once')+.1,c('away',1)+.3,.18,.08)
add(whoosh(.35,300,3000),c('get loud')-.03,.22);at(HN,c('loud')+.05,.06)
at(PT,c('bang')-.02,.2);at(CR,c('pots')+.3,.1);steps(c('bang'),c('yell')-.05,.24,.14)
at(PT,c('yell')+.1,.1);at(HN,c('hey bear')+.0,.05)
steps(c('most bears')+.05,c('brenda leaves')-.1,.2,.13);[at(fxs['flipflop'],c('most bears')+.1+i*.3,.05) for i in range(3)]
at(cut(TY,1.2),c('brenda leaves')+.1,.14);add(ding(620),c('review')+.05,.2);add(crunch(),c('review')+.35,.12)
at(cut(G,1.4),c('if she')+.05,.14);steps(c('if she'),c('closer')+.4,.22,.14)
add(thud(),c('stand')+.12,.3);add(ding(1320),c('ground'),.13);at(cut(GH,1.1,.3),c('bear',3)-.02,.2);add(boing(),c('spray')+.1,.13)
# don't
at(SQ,de+.1,.05);[at(CL,c('not play')+i*.16,.1) for i in range(8)];add(popS(240,.15),c('dead')-.02,.2);add(buzz(),c('dead')+.2,.13)
at(cut(G,.9),c("that's grizzly")-.05,.16);add(thud(),c('rules')-.05,.18);add(popS(520,.08),c('genius')+.05,.16)
[add(ding(1000),c('if a black')-.1+i*.16,.13) for i in range(2)];[add(thud(),c('fight')+.02+i*.17,.2) for i in range(4)];add(whoosh(.3,300,2200),c('go for')-.05,.18);add(ding(1700),c('face')+.25,.16)
# snacks
[add(crunch(),c('and why')+.1+i*.4,.16) for i in range(4)];at(cut(fxs['sniff'],.8),c('you took')+.1,.06);at(SQ,c('bed')+.05,.06);add(buzz(),c('dumbass')+.35,.12)
add(whoosh(.45,300,1500),c('food goes')+.2,.16);add(thud(),c('the car')-.05,.22);add(ding(1320),c('car')+.05,.2)
at(cut(G,.5),c('or a')-.1,.1);at(SN,c('or a')+.1,.07);add(ding(1420),c('can')+.26,.12)
add(buzz(),c('tent',2)+.22,.13);at(G,c('never in')+.1,.08)
# recap
steps(c('so no'),c('so no')+.4,.13,.13);at(cut(fxs['brake'],.5),c('running')-.0,.08);add(ding(1320),c('running')+.25,.22)
add(whoosh(.3,300,2200),c('look big',1)-.02,.16);add(ding(1420),c('big',1)+.05,.22);at(SQ,c('back up')+.1,.06);add(ding(1520),c('slow')+.08,.22)
at(PT,c('get loud',1)-.02,.26);add(ding(1620),c('loud',1)+.08,.22)
bed(fxs['water'],c('and go find')-.05,c('because')-.05,.03);at(GU,c('and go find')-.1,.06);add(ding(1320),c('pants',1)+.4,.1)
add(whoosh(.8,250,2400),c('because')+.05,.16);at(cut(G,.55,.2),D-.5,.12)
dip(dc-.02,de)
