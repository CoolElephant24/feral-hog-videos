"""Indexed version of join2.py: chunks printed as '#<i>@@<base64>@@', so they can be fetched in parallel. python3 join3.py N out"""
import json,glob,re,base64,sys,os
P={}
for f in sorted(glob.glob('/tmp/claude-tool-results/*/toolu_*.txt')+glob.glob('/root/.claude/projects/*/*/tool-results/toolu_*.txt'),key=os.path.getmtime):
    try: s=json.load(open(f))['data'].get('stdout','')
    except Exception: continue
    m=re.match(r'^#(\d+)@@([A-Za-z0-9+/=]+)@@\s*$',s)
    if m: P[int(m.group(1))]=m.group(2)
open(sys.argv[2],'wb').write(base64.b64decode(''.join(P[i] for i in range(int(sys.argv[1])))));print([len(P[i]) for i in range(int(sys.argv[1]))])
