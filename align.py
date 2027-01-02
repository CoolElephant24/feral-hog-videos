import json,re,subprocess,numpy as np
from pocketsphinx import Decoder
T=json.load(open('timing.json'));W=T['words']
pcm=subprocess.run(['ffmpeg','-v','error','-i','voice.wav','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
d=Decoder(samprate=16000,bestpath=False,beam=1e-80,wbeam=1e-60,pbeam=1e-80)
for q,p in(('snowbank','S N OW B AE NG K'),('brenda','B R EH N D AH'),('dumber','D AH M ER'),('dumbass','D AH M AE S'),('clingy','K L IH NG IY'),('wobbles','W AA B AH L Z'),("pin's",'P IH N Z'),("trevor's",'T R EH V ER Z'),('trevor','T R EH V ER'),('nachos','N AA CH OW Z'),('piata','P IH N Y AA T AH'),('zigzags','Z IH G Z AE G Z'),('buzzing','B AH Z IH NG'),('snorkel','S N AO R K AH L'),('stingers','S T IH NG ER Z'),('bingo','B IH NG G OW')):
    if d.lookup_word(q) is None:
        d.add_word(q,p,True)
ws=[re.sub(r"[^a-z']",'',w[0].lower()) for w in W]
for w in set(ws):
    if d.lookup_word(w) is None: print('missing',w)
d.set_align_text(' '.join(ws));d.start_utt();d.process_raw(pcm,full_utt=True);d.end_utt()
S=[(re.sub(r'\(\d+\)','',s.word),s.start_frame/100,s.end_frame/100) for s in d.seg() if not s.word.startswith('<') and not s.word.startswith('[')]
print(len(S),len(W));json.dump(S,open('align2.json','w'))
for (w,a,b),(x,s,e) in zip(W,S): print(f"{w}@{a:.2f}->{s:.2f}"+(' **' if abs(a-s)>.12 else ''),end='  ')
