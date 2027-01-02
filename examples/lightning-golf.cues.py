F=fxs
tr=lambda x:x[max(0,int((peak(x)-.05)*sr)):]
at=lambda x,t,g:add(x,t-min(.12,peak(x)),g)
cut=lambda x,d,o=.12:(lambda y:(y.__setitem__(slice(-int(o*sr),None),y[-int(o*sr):]*np.linspace(1,0,int(o*sr))),y)[1])(x[:int(d*sr)].copy())
c=cue;dc=c("don't")-.04
TH=F['thunder'];RA=F['rain'];GH=tr(F['golfhit']);TO_=F['toaster'];CRK=F['creak'];ZP=tr(F['zap']);CO=F['coil'];PI_=F['piano'];AW=F['aww'];SPL=F['splash'];BE=tr(F['bell']);TOO=F['toot'];SQ=tr(F['squeak']);DR=F['doorrun'];CR=F['crash'];CK=tr(F['click']);WM=F['winmotor'];BI=F['birds'];SN=tr(F['sniff'])
def steps(a,b,d,g=.1):
    t=a
    while t<b: add(thud(),t,g);t+=d
strike=lambda t,g=.4,d=1.6:at(cut(TH,d,min(.5,d*.7)),t,g)
sunny=(c('now the'),c('so outs'))
# rain bed everywhere but sunshine and studios
for a,b,vo in((0,c('lightning just'),.1),(c('dumbass'),c('lightning has'),.1),(c('so it hits'),c('and step three'),.08),(c('every golfer'),c('like the'),.09),(c('like the'),c('not the little'),.03),(c('not the little'),c('three wait'),.1),(c('three wait'),c('now the'),.03),(c('trees'),c('ins'),.08),(c('buildings'),c('thirty',1),.08),(c('and trevor'),D,.06)): bed(RA,a,b,vo)
# opening
strike(.04,.12,.7);bed(CO,0,1.4,.07);add(popS(500,.12),c('up')-.02,.2)
add(popS(),c('lightning just')+.02,.2);at(ZP,c('picked')-.02,.16);add(boing(),c('picked')+.1,.1);add(ding(1100),c('you')+.02,.08)
add(thud(),c('dumbass')-.03,.35);bed(CO,c('dumbass'),c('if a')-.15,.05)
strike(c('hits')+.02,.08,1.2);steps(c('if a'),c('do not')-.1,.19,.1)
add(buzz(),c('not')+.18,.12);add(thud(),c('not')-.02,.3);at(CRK,c('hide')+.1,.08);add(buzz(),c('tree')+.25,.1)
# dating app
add(popS(420),c('lightning',1),.15);at(BE,c('type')+.1,.03)
add(CK,c('tall')-.02,.3);add(ding(1210),c('tall')+.03,.13);add(CK,c('pointy')-.02,.3);add(ding(1440),c('pointy')+.03,.13)
at(AW,c('field')-.1,.05);at(SQ,c('alone')+.3,.03)
add(ding(1320),c('perfect')-.02,.13);add(ding(1760),c('perfect')+.12,.12);at(AW,c('match')+.05,.06)
# strike, side flash, silence, toast
strike(c('hits',1)+.05,.17,.6);add(crunch(),c('hits',1)+.15,.07);at(CRK,c('the tree')+.1,.08)
add(whoosh(.7,300,3600),c('jumps')-.05,.2);at(ZP,c('sideways')+.05,.16);bed(CO,c('then jumps'),c('into')-.1,.06)
Y=c('into you')+.38;at(ZP,Y+.38,.14);bed(CO,Y+.1,Y+.45,.07)
A=Y+.5;strike(A+.02,.5,.55);at(TO_,A+.57,.55);dip(A-.05,c('two for')-.03)
add(BE[:int(.5*sr)],c('two for')+.0,.06);add(crunch(),c('one')+.02,.18);add(crunch(),c('one')+.2,.12)
# three
add(ding(1100),c('step')-.02,.13);add(popS(620,.12),c('three')-.02,.22);add(boing(),c('the one')+.1,.07)
add(GH,c('golfer')-.02,.3);add(GH,c('screws')-.0,.15);strike(c('up',1)+.1,.06,.8)
# trevor
at(CRK,c('feels')+.05,.09);add(popS(),c('trevor')-.05,.25);at(CRK,c('trevor')+.15,.1)
for h in(c("trevor's"),c('hit eleven'),c('eleven')+.1,c('times')): strike(h+.02,.1,.35)
add(ding(520),c('times')+.15,.07);at(CRK,c('he says')+.1,.1);at(PI_,c('fine')-.1,.05);add(thud(),c('fine')+.42,.3)
# one
add(popS(),c('one get')-.02,.25);steps(c('get'),c('building')+.3,.185,.11);at(DR[:int(.5*sr)],c('real')-.1,.04)
add(ding(1320),c('clubhouse')+.1,.13);add(ding(1760),c('clubhouse')+.22,.1);add(crunch(),c('clubhouse')+.5,.12)
at(CRK,c('not the little')+.1,.06);add(buzz(),c('hut')+.05,.12)
add(CR[:int(.9*sr)],c('sticks')-.1,.07);add(crunch(),c('sticks')-.05,.1);add(thud(),c('sticks')+.1,.25);at(TOO,c('dream')+.15,.08)
# two
add(popS(),c('two no')-.02,.25);strike(c('building',1)+.2,.12,1.2)
add(thud(),c('find')-.08,.2);add(ding(1320),c('car')+.02,.14)
for i in range(2): add(thud(),c('hard')+.05+i*.2,.28)
add(WM[:int(.5*sr)],c('windows')-.05,.08);b=c('windows')+.4;add(thud(),b,.45);at(SQ,b+.05,.1);at(ZP,b,.1)
at(SQ,c('and no')+.1,.05);add(buzz(),c('golf cart')+.05,.12);at(TOO,c('cart')+.3,.07)
add(popS(),c("that's a lawn"),.2);at(SQ,c('chair')+.1,.07)
at(SPL,c('with a')+.38,.34);bed(F['bubbles'],c('steering')+.2,c('three wait')-.1,.12);add(oink(),c('wheel')+.12,.14)
# three
add(popS(),c('three wait')-.02,.25);add(ding(1320),c('thirty')+.1,.1)
for i in range(7): add(CK,c('after the')+i*.2,.16)
strike(c('more')-.02,.12,.6);add(popS(),c('more')+.18,.25);add(BE,c('thunder',1)+.1,.06)
add(buzz(),c('over')-.0,.14);at(AW,c('over')+.1,.06)
# sun
bed(BI,sunny[0]-.05,dc-.05,.07);add(ding(1560),c("sun's"),.1);at(SQ,c('finish')+.1,.05);steps(c('now the'),c('and you want')-.1,.35,.08)
add(thud(),dc+.02,.4);add(buzz(),dc+.25,.14)
bed(BI,c('lightning can'),c('so outs')-.1,.05);strike(c('can')+.1,.1,1.0)
add(whoosh(.8,300,3000),c('ten')-.05,.16);h=c('from')-.15;at(ZP,h,.1);strike(h+.05,.08,.6)
add(popS(300,.14),c("and you're"),.15);add(ding(400),c('nineteen'),.14);at(TOO,c('nineteen')+.5,.07)
at(AW,c('let it go')-.05,.09);at(SN,c('go')+.1,.07)
# ins and outs
add(popS(),c('so outs')+.02,.25);add(thud(),c('2027'),.25)
add(buzz(),c('trees'),.12);at(CRK,c('trees')+.1,.08);add(buzz(),c('golf carts'),.12);bed(F['bubbles'],c('golf carts'),c('ins')-.1,.14)
add(ding(1100),c('ins'),.12)
for i,w in enumerate(('buildings','cars','nachos')): add(ding(1320+i*220),c(w)+.02,.14)
at(cut(F['honk'],.5),c('cars')+.25,.04);add(crunch(),c('nachos')+.2,.24);add(crunch(),c('nachos')+.45,.16);add(oink(),c('of')-.05,.07)
# trevor twelve
at(CRK,c('and trevor'),.07);H=c('twelve')-.42;strike(H+.03,.5,.5);add(crunch(),H+.1,.13);dip(H-.3,c('twelve')-.05)
add(CK,c('twelve')-.06,.2);add(ding(520),c('times',1)+.35,.08)
# loop
bed(CO,c('it can'),D,.07);add(popS(500,.14),c('it can')+.1,.16);add(boing(),c('always')+.1,.07);add(whoosh(.5,300,2400),c('uh')+.1,.14);at(ZP,c('buddy')+.15,.1)
dip(dc-.02,c('lightning can')-.05)
