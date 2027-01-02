F=fxs
tr=lambda x:x[max(0,int((peak(x)-.05)*sr)):]
at=lambda x,t,g:add(x,t-min(.12,peak(x)),g)
cut=lambda x,d,o=.12:(lambda y:(y.__setitem__(slice(-int(o*sr),None),y[-int(o*sr):]*np.linspace(1,0,int(o*sr))),y)[1])(x[:int(d*sr)].copy())
c=cue;dc=c("don't")-.04
BZ=F['beeswarm'];B1=F['beeone'];PN=tr(F['pinata']);CS=tr(F['cakesplat']);PH=F['partyhorn'];BG=F['bingo'];SPL=F['splash'];BUB=F['bubbles'];SQ=tr(F['squeak']);DR=F['doorrun'];CK=tr(F['click']);AW=F['aww'];PI_=F['piano'];SN=tr(F['sniff']);TY=F['typing'];BE=tr(F['bell']);BI=F['birds'];G=F['growl'];TOO=F['toot']
def steps(a,b,d,g=.1):
    t=a
    while t<b: add(thud(),t,g);t+=d
SIL=c('snorkel')+.56;ST=c('and step')-.07;KL=c('kevin lives')-.28;Z=c('buzzing')
# swarm bed: loud when it is on screen, muffled behind glass, gone in studios
for a,b,vo in((0,c("that wasn't"),.13),(c("that wasn't"),c('if bees'),.07),(c('if bees'),c('you need'),.1),(c('you need'),c('they brought'),.05),(c('one run'),c('three get'),.085),(c('three get'),c('shut')+.08,.07),(c('shut')+.1,c('a few'),.025),(c('three beats'),c('damn'),.035),(c('and if one'),dc-.02,.06),(c('that tells'),c('great'),.07),(c('so run'),c('get inside')+.2,.08),(Z,D,.16)): bed(BZ,a,b,vo)
# opening
add(PN,.0,.42);add(popS(500,.12),c('four')-.04,.2);at(cut(G,.9),c('four')+.05,.12);add(thud(),c('four')-.03,.35)
add(buzz(),c("that wasn't")+.15,.1);add(ding(1320),c('piñata')+.03,.13);at(SQ,c('piñata')+.3,.05)
add(thud(),c('dumbass')-.03,.3);steps(c('if bees'),c('do not')-.1,.17,.1);add(cut(PH,.8),c('birthday')-.02,.12)
add(whoosh(.7,300,2600),c('do not')-.05,.2);add(buzz(),c('not')+.15,.12)
at(SPL,c('pool')+.1,.4);dip(c('you need')-.05,c('and step')-.1,.1)
bed(BUB,c('you need')-.05,c('they brought')-.04,.16);add(CK,c('wait')+.05,.2);add(CK,c('wait')+.3,.2)
add(popS(400),c('chairs')-.04,.18);add(popS(520),c('chairs')+.1,.15);add(popS(640),c('chairs')+.22,.14);add(ding(1560),c('chairs')+.35,.07)
bed(BUB,c('kevin brought')-.05,SIL-.05,.16);add(popS(420),c('kevin')-.02,.2);at(cut(B1,.9),c('snorkel')+.1,.1)
at(cut(SPL,.6),SIL+.03,.3);at(TOO,SIL+.55,.13)
# tease, cartoons
add(ding(1100),ST+.1,.14);add(ding(1650),ST+.22,.12);at(AW,c('stupid')+.1,.05);at(SN,c('nobody')+.15,.04)
add(CK,c('i know')-.03,.3);bed(TY,c('every')-.05,c('cartoons are')-.1,.03);add(boing(),c('works')+.05,.12)
at(SQ,c('cartoons are')+.05,.03);add(thud(),c('idiots')+.12,.14);at(PI_,c('idiots')+.25,.04)
# one
add(popS(),c('one run')-.02,.25);steps(c('run'),c('and no')-.1,.17,.12)
for i in range(4): at(SQ,c('no zigzags')+i*.3,.04)
add(buzz(),c('zigzags'),.12)
steps(c("if there's"),c('go through')-.05,.17,.1);add(CS,c('go through')-.05,.4);add(thud(),c('go through')-.03,.35);add(cut(PH,.8),c('cake',1)+.25,.14)
# two
add(popS(),c('two pull')-.02,.25);add(whoosh(.4,500,2600),c('shirt'),.16);steps(c('pull'),c('but keep'),.2,.08);add(ding(1320),c('eyes')+.05,.13)
add(boing(),c('yep')+.05,.12);add(boing(),c('belly')+.02,.12);at(SQ,c('button')+.05,.07);steps(c('keep running'),c('three get')-.1,.16,.12)
# three
add(popS(),c('three get')-.02,.25);steps(c('get in'),c('house')+.4,.17,.12);add(thud(),c('car')-.1,.16);add(ding(1320),c('car')+.1,.12)
h=c('shut')+.08;at(DR[:int(.5*sr)],h-.12,.12);add(thud(),h,.34);add(crunch(),h+.05,.07);at(AW,h+.5,.07);add(ding(1440),c('everything')+.12,.1)
at(cut(B1,1.0),c('a few')+.05,.07);at(cut(B1,1.0),c('bees get')+.45,.06);add(ding(1320),c("that's")+.1,.13)
add(popS(620),c('three beats')-.02,.2);add(popS(520),c('beats')-.02,.18);add(thud(),c('four thousand',1)-.02,.3)
add(crunch(),c('damn')+.02,.2);add(popS(300,.14),c('damn')+.1,.2);at(cut(B1,.8),c('kevin',1)+.15,.1)
# nose, swatter
steps(c('and if one'),c('nose'),.19,.09);at(cut(B1,1.1),c('one lands')+.1,.14);add(boing(),c('nose')-.05,.1)
add(whoosh(.5,300,1800),c('want'),.15);at(SQ,c('smack'),.02);add(thud(),dc+.02,.4);add(buzz(),dc+.25,.14)
h=c('squash')+.19;add(thud(),h,.5);at(SQ,h+.05,.14);add(CS[:int(.5*sr)],h,.12);at(F['gashiss'][:int(1.2*sr)],c('smell')-.15,.05)
add(popS(300,.14),c('get him')-.03,.2);at(cut(G,.8),c('him')+.1,.14)
at(BE,c('great')+.05,.05);at(cut(G,.9),c('full')-.05,.12);add(thud(),c('full')-.05,.28)
# stingers
bed(BI,c("once you're"),c('scrape')-.05,.04);add(whoosh(.5,700,3600),c('scrape'),.13);h=c('out fast');add(popS(700,.1),h,.3);add(ding(1320),c('fast'),.12)
at(AW,c('a credit')+.0,.08);add(ding(1560),c('works'),.12);add(CK,c('first time')+.2,.3);add(buzz(),c('first time')+.32,.15);add(buzz(),c('ever'),.1)
bed(F['heart'],c('lots'),c('call')-.1,.12);add(thud(),c('stings')-.03,.2);add(thud(),c('trouble')-.03,.2)
for i,f in enumerate((1210,697,697)): add(ding(f),c('911')+i*.16,.1)
# bingo
add(cut(PH,.7),c('nobody had')-.05,.06);at(AW,c('bees on')+.1,.06);add(popS(420),c('card')-.15,.15)
at(SN,c('well')+.5,.05);at(F['button'],c('did')+.1,.16);add(thud(),c('did')+.1,.26);add(ding(1760),c('did')+.12,.14)
for i,w in enumerate(('run straight','cover your','get inside','stay out')): add(thud(),c(w,1 if i==0 else 0)+.08,.3);add(ding(1100+i*180),c(w,1 if i==0 else 0)+.12,.12)
add(thud(),c('get inside')+.25,.3);at(SPL[:int(.5*sr)],c('the pool',1),.1)
at(BG,c('bingo',1)+.02,.22);add(cut(PH,.8),c('bingo',1)+.28,.14);add(oink(),c('bingo',1)+.42,.16)
at(cut(B1,.8),c('kevin lives'),.06);at(PI_,c('here')-.05,.05)
# loop
bed(BI,c('because'),Z-.05,.05);add(PN,Z+.0,.3);at(cut(G,.7),Z+.25,.1);dip(SIL-.02,ST-.05,.0);dip(dc-.02,c('squash')-.1)
