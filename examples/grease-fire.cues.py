F=fxs
tr=lambda x:x[max(0,int((peak(x)-.05)*sr)):]
SZ=F['sizzle'];LC=F['lidclang'];FB=F['fireball'];SQW=F['squawk'];KN=tr(F['knob']);IG=F['ignite'];EX=F['explode'];AW=F['aww'];PI_=F['piano'];AL=F['alarm'];BU=F['bubbles'];G=F['growl'];SI=F['siren'];TR=F['tramp'];DN=F['dunk'];SN=tr(F['sniff']);SPL=F['splash'];SQ=tr(F['squeak']);TO=F['toot'];BE=tr(F['bell']);CO=F['coil'];DR=F['doorrun'];CR=F['crash'];SP=F['speaker'];PN=F['penguin'];CK=tr(F['click'])
LCt=LC[int(.78*sr):]
at=lambda x,t,g:add(x,t-min(.12,peak(x)),g)
cut=lambda x,d,o=.12:(lambda y:(y.__setitem__(slice(-int(o*sr),None),y[-int(o*sr):]*np.linspace(1,0,int(o*sr))),y)[1])(x[:int(d*sr)].copy())
c=cue;dc=c("don't")-.04;bm=c('boom');nw_=c('now the')
SZL=norm(SZ[int(.9*sr):int(2.1*sr)])
def steps(a,b,d,g=.1):
    t=a
    while t<b: add(thud(),t,g);t+=d
# opening
bed(SZL,0,1.9,.05);add(cut(IG,1.2),0,.16);at(SPL,.25,.07);add(popS(400),c('down')-.03,.25);add(boing(),c('down')+.25,.08)
# grease appears
bed(SZL,1.9,c('grease')+.3,.035);add(cut(IG,1.1),c('catches')-.1,.28);at(SQ,c('fire')+.25,.06)
bed(SZL,c('while you'),c('water sinks'),.05) if False else bed(SZL,c("while you're"),c('water',2)-.1,.045)
at(SQW,c('cooking')+.02,.07);add(whoosh(.3,300,1800),c('dinner')-.05,.12)
add(buzz(),c('not')+.18,.12);add(thud(),c('not')-.02,.25);add(whoosh(.5,250,1600),c('throw')-.02,.2);add(buzz(),c('water',1)+.25,.1)
# sinking
at(SPL,c('water',2)+.1,.15);bed(BU,c('water',2)+.1,c('steam')-.1,.28);add(popS(300,.14),c('sinks'),.15)
add(whoosh(1.0,300,5000),c('to steam')-.1,.16);at(G[:int(.8*sr)],c('steam'),.06);add(cut(F['gashiss'],1.2),c('flashes')+.3,.16)
# BOOM
add(EX,bm+.16,.45);add(FB,bm-.25,.55);add(thud(),bm+.1,.45);add(crunch(),bm+.35,.14)
bed(F['crackle'],nw_-.3,c('and the chicken')-.1,.25);bed(SZL,nw_-.3,c('and the chicken')-.1,.02)
for i in range(4): add(ding(2600)[:int(.16*sr)],nw_+i*.56+.02,.09)
at(PI_,c('chicken')-.1,.04);at(SQW,c('chicken')+.42,.08);add(thud(),c('raw')-.02,.4);at(TO,c('raw')+.3,.1)
# tease
add(ding(1100),c('step')-.02,.14);add(popS(620,.12),c('three')-.02,.2);steps(c('everybody'),c('i know')-.1,.2,.09);at(cut(IG,1.2),c('everybody'),.1)
# I know, kindergarten
bed(SZL,c('i know'),c('fire water')-.05,.04);add(ding(880),c('fire water'),.07);add(ding(1100),c('water',3),.08);at(AW,c('learned'),.05);add(ding(1560),c('kindergarten')+.1,.13)
# walter
add(popS(),c('walter')-.05,.25);at(PN,c('this is'),.05);at(SPL,c("walter's")-.05,.05);add(boing(),c('new')+.05,.1);at(SN,c('guy')+.15,.05)
at(TO,c('first')+.05,.1);at(BE,c('day')+.1,.05);at(SPL,c('day')+.15,.05)
add(cut(IG,1.8),c('burn')-.1,.13);at(cut(SI,1.3),c('down',1)-.1,.06)
# sid
ss=c('sid');add(whoosh(.3,2200,300),ss-.3,.2);add(LCt,ss-.1,.35);add(thud(),ss-.04,.4);add(ding(520),ss+.3,.05)
at(G[:int(.5*sr)],c('the lid')+.1,.05);at(F['glug'] if 'glug' in F else BU[int(1.3*sr):int(1.9*sr)],c('job')+.1,.1)
at(SQ,c('hates')+.1,.06);add(buzz(),c('everybody',1)+.05,.1)
# ONE
add(popS(),c('one oven')-.02,.25);add(thud(),c('mitt')-.02,.25);bed(SZL,c('one oven'),c('pan')-.1,.045)
add(whoosh(.9,250,1500),c('metal')-.05,.14);add(cut(F['dig'],.7),c('lid over')-.1,.05);add(LCt,c('pan')-.02,.34);add(ding(1320),c('pan')+.12,.12)
add(whoosh(.7,300,2600),c('slide it')+.05,.2);at(SQW,c('not a frisbee')-.0,.06);add(crunch(),c('frisbee')-.05,.25);add(buzz(),c('frisbee')+.12,.1);add(oink(),c('frisbee')+.3,.14)
bed(SZL,c('no lid')-.05,c('sheet'),.045)
add(whoosh(.4,300,2200),c('cookie')-.05,.16);add(LCt,c('sheet')+.06,.28);[add(thud(),c('sheet')+.12+.09*i,.1) for i in range(4)];add(ding(1320),c('sheet')+.18,.1)
# TWO
add(popS(),c('two')-.02,.25);at(SQ,c('burner')+.1,.05);add(KN,c('off')-.04,.6);add(ding(1320),c('off')+.08,.12)
bed(SZL,c('yeah'),c('you were')-.1,.07);add(cut(IG,1.0),c('still',1)-.1,.12);at(TO,c('on',4)+.2,.07)
steps(c('you were'),c('three leave')-.15,.16,.1);at(cut(SI,1.0),c('screaming')-.05,.05)
# THREE
add(popS(),c('three leave')-.02,.25);add(LCt,c('leave')-.06,.2);add(ding(1100),c('on until'),.07)
for i in range(7): add(CK,c('pan is')+i*.16,.14)
add(ding(1560),c('cool'),.14);[add(thud(),c('completely')+.17*i,.06) for i in range(4)]
add(whoosh(1.2,2000,250),c('no air')+.05,.12);at(cut(F['sputter'],.8),c('no fire')-.15,.12);add(popS(220,.18),c('no fire')+.35,.16)
at(SQ,c('no peeking')+.05,.07);add(LCt,c('peeking')-.03,.4);add(buzz(),c('peeking')+.15,.12)
# outside
steps(c('now you want'),dc-.1,.37,.1);bed(SZL,c('now you want'),dc-.05,.05);add(ding(1100),c('outside')+.0,.07)
add(thud(),dc+.02,.4);add(buzz(),dc+.25,.14)
add(whoosh(.7,400,3000),c('you trip')-.05,.24);at(SPL,c('you trip')+.45,.14);add(CR,c("now you're")-.62,.18);add(LCt,c("now you're")+.0,.18);at(AW,c('wearing')+.05,.04);bed(SZL,c("now you're"),c('and no flour')-.1,.05)
# flour
add(whoosh(.4,300,2200),c('flour')-.1,.14);add(buzz(),c('flour')+.18,.12)
at(SQ,c('flour',1)+.1,.06);add(EX,c('burns')+.12,.16);add(cut(FB[int(.4*sr):],.9,.4),c('burns')+.05,.22)
bed(SZL,c("you're not putting"),c('still burning')-.1,.055);add(crunch(),c('breading')-.02,.25);add(oink(),c('it still')+.08,.06)
# out
add(cut(IG,1.2),c('still burning')-.02,.2);steps(c('everybody out'),c('shut')-.05,.13,.11);at(cut(SI,1.5),c('everybody out')+.05,.05)
add(DR[:int(.5*sr)],c('shut')-.02,.03);add(thud(),c('door')+.1,.6);add(CR[:int(.5*sr)],c('door')+.1,.14)
[add(ding(f),c('call 911')+i*.11,.08) for i,f in enumerate((1210,1340,1340))];at(cut(SI,1.0),c('911')+.1,.09)
# recap
add(LCt,c('on burner')-.1,.35);add(ding(1320),c('on burner')+.08,.14);add(KN,c('off',1)-.04,.5);add(ding(1440),c('off',1)+.08,.14);add(ding(1560),c('covered')+.08,.14)
steps(c('and walter'),c('your resolution')-.1,.27,.07);at(AW,c('goes')+.0,.11)
at(PI_,c('your resolution')-.05,.05);at(BE,c('lasted')-.05,.05);add(thud(),c('it lasted')+.05,.25);at(TO,c('days')+.25,.12)
add(whoosh(.7,250,2200),c('because')+.02,.16);add(cut(IG,.9),D-.75,.14);bed(SZL,c('because'),D,.05)
dip(nw_-.62,nw_);dip(bm-.02,bm+.3);dip(dc-.02,c('you trip')-.05)
