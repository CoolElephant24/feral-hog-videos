SO=fxs['sonar'];BU=fxs['bubbles'];SH_=fxs['shatter'];PI_=fxs['piano'];WM=fxs['winmotor'];SPL=fxs['splash'];WA=fxs['water'];CL=fxs['click'];SQ=fxs['squeak'];FH=fxs['foghorn'];CR=fxs['crash'];HK=fxs['honk'];GU=fxs['gulls'];BT=fxs['button'];MB=fxs['mwbeep'];IN=fxs['inflate']
tr=lambda x:x[max(0,int((peak(x)-.05)*sr)):]
CL=tr(CL);SQ=tr(SQ);SPL=tr(SPL)
at=lambda x,t,g:add(x,t-min(.12,peak(x)),g)
cut=lambda x,d,o=.12:(lambda y:(y.__setitem__(slice(-int(o*sr),None),y[-int(o*sr):]*np.linspace(1,0,int(o*sr))),y)[1])(x[:int(d*sr)].copy())
c=cue;dc=c("don't")-.02;de=c('swim now')-.07
W_=lambda a,b,g:bed(WA,a,b,g);B_=lambda a,b,g:bed(BU,a,b,g)
# lake ambience outside, muffled bubbles below
W_(0,c("it's a"),.09);W_(c('but the lake'),c("it's like"),.09);W_(c('and if it'),c('and if it')+.5,.08);W_(c('and if it')+.5,c('the whole'),.22);W_(c('the whole'),c('and you sink'),.19)
B_(c('and you sink'),c('congratulations')-.1,.26);B_(c('congratulations'),c("that's phil"),.07);B_(c("that's phil"),c("so here's"),.11);W_(c("so here's"),c("and you've"),.09)
W_(c('one seat'),c('right away'),.07);W_(c('once the'),c("window's dead"),.12);W_(c("window's dead"),c('escape tool'),.07);W_(c('not the'),c("you're toothpaste"),.07);W_(c('and do not'),c("where's your"),.1);B_(c('down',1)-.05,dc,.1);W_(de,c('and leave'),.1);B_(c('and leave'),c('so belt'),.11);W_(c('so belt'),D,.08)
# cold open
at(SPL,.12,.26);at(SO,c('submarine')+.28,.3);at(SO,c('now')+.5,.12);add(crunch(),c('now')+.42,.14)
add(popS(380),c('not'),.32);at(SQ,c('door')+.1,.07);add(buzz(),c('door')+.42,.18)
add(popS(),c("it's a")+.03,.2);add(boing(),c('door',1)+.25,.14)
add(thud(),c('leaving')+.38,.24);[add(ding(1100+140*i),c('leaving')+.5+i*.08,.1) for i in range(4)]
at(SQ,c('is leaning')+.05,.09);add(thud(),c('is leaning')+.1,.26);add(boing(),c('side')+.35,.12)
for i in range(4): at(SQ,c('pushing')-.05+i*.42,.07)
at(PI_,c('with a guy')-.02,.17);add(crunch(),c('playing')+.5,.12)
at(CL,c('and if it')+.32,.25);at(SPL,c('open',1)+.05,.18)
at(SPL,c('the whole')-.12,.24);add(boing(),c('comes')+.1,.12);at(SPL,c('in')+.22,.2)
at(FH,c('and you sink')+.1,.12);add(whoosh(1.2,1800,200),c('sink')-.05,.24)
at(ding(1320),c('congratulations')+.05,.24);add(crunch(),c('aquarium')+.35,.15)
add(popS(240,.16),c('phil')-.05,.3);add(popS(420,.08),c('phil')+.3,.15)
add(thud(),c("he's")+.17,.22);add(ding(980),c("he's")+.2,.12);at(SQ,c('redecorating')+.1,.05)
at(SO,c("so here's")+.15,.12);0
for i in range(5): add(popS(900 if i%2 else 1100,.05),c("and you've")+.05+i*.26,.18)
add(ding(1560),c('one minute')+.05,.2)
add(popS(),c('one seat')-.02,.25);at(CL,c('off')-.02,.5);add(whoosh(.35,600,2600),c('off')+.05,.22);add(ding(1320),c('off')+.14,.18)
add(popS(),c('two window')-.02,.25);at(cut(WM,.8),c('window down')+.08,.2);add(ding(1320),c('window down')+.75,.18)
for i in range(3): at(BT,c('right away')+.05+i*.39,.18)
add(ding(1320),c('while it'),.18);at(fxs['zap'],c('works')+.0,.07)
add(whoosh(1.1,250,1400),c('once the')+.1,.18);at(SQ,c('glass')+.1,.08);add(popS(240,.16),c('up against')+.2,.2)
at(SQ,c('that window')+.1,.08);at(SQ,c('that window')+.7,.08);add(buzz(),c("isn't")+.12,.26)
for i in range(4): at(CL,c("window's dead")+.12+i*.24,.24)
H=c('with an')-.24+.02
H=c('window',2)-.02
at(SH_,H,.3);add(thud(),H,.3);add(whoosh(.3,500,2600),H-.3,.2)
add(whoosh(.5,300,2600),c('escape tool')-.05,.2);add(ding(1320),c('escape tool')+.28,.26)
hw=c('windshield')+.05
add(thud(),hw,.4);add(boing(),hw+.04,.22);add(buzz(),hw+.34,.18);at(cut(fxs['chatter'],.6),hw+.1,.14)
hf=c('forehead')-.02
add(thud(),hf+.03,.27);[add(popS(1300+180*(i%3),.07),hf+.2+i*.11,.1) for i in range(5)]
add(popS(),c('three')-.02,.25);at(SPL,c('window',3)+.15,.16)
add(popS(300,.14),c('kids first')+.05,.26);at(SQ,c('kids first')+.2,.12);at(SPL,c('then you')+.05,.2)
at(SQ,c('yes through')+.1,.09);at(SQ,c('yes through')+.75,.09);add(popS(200,.18),c('the window',1)+.35,.2)
at(IN,c("you're toothpaste")-.0,.16);add(popS(260,.2),c("you're toothpaste")+.12,.34);add(ding(1500),c('now',1)+.05,.2)
add(popS(380),c('not',3),.3);at(cut(MB,.5),c('not',3)+.42,.07);add(buzz(),c('first',1)+.3,.18)
add(popS(620,.08),c("where's your")-.05,.2)
add(popS(180,.2),c('down',1)+.35,.18)
at(SPL,c('swim now')+.05,.24);at(SPL,c('swim now')+.75,.1);at(cut(MB,.45),c('later')+.05,.09)
add(boing(),c('fries')+.12,.12);add(buzz(),c('fries')+.28,.14)
add(crunch(),c('wants')+.1,.2);add(crunch(),c('fries',1)+.34,.2);add(oink(),c('fries',1)+.55,.1)
at(CL,c('off',1)-.02,.45);add(ding(1320),c('off',1)+.06,.26)
at(cut(WM,.5),c('window down',1)+.0,.18);add(ding(1320),c('window down',1)+.33,.26)
at(SQ,c('kids out')+.05,.1);add(ding(1320),c('kids out')+.14,.26)
at(SPL,c('then you',1)+.05,.22);add(ding(1320),c('then you',1)+.17,.26)
add(whoosh(.7,250,2400),c('because')+.1,.16);at(SPL,c('remember')+.35,.12)
dip(dc-.02,de)
