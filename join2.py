import json,glob,os,re,base64,sys
fs=sorted(glob.glob('/tmp/claude-tool-results/*/toolu_*.txt')+glob.glob('/root/.claude/projects/*/*/tool-results/toolu_*.txt'),key=os.path.getmtime);P=[]
for f in fs:
    try: s=json.load(open(f))['data'].get('stdout','')
    except Exception: continue
    m=re.match(r'^@@([A-Za-z0-9+/=]+)@@\s*$',s)
    if m: P.append(m.group(1))
P=P[-int(sys.argv[1]):]; open(sys.argv[2],'wb').write(base64.b64decode(''.join(P))); print([len(p) for p in P])
