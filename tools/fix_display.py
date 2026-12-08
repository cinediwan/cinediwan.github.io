#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Latinise Arabic-Indic digits in DISPLAY strings only (Cine Diwan)."""
import json, re, sys, os, glob
AR = re.compile(r'[\u0660-\u0669]')
MAP = {ord(c): str(i) for i, c in enumerate('٠١٢٣٤٥٦٧٨٩')}
MAP[ord('\u066C')] = ','
def fix(s):
    return s.translate(MAP) if isinstance(s, str) and AR.search(s) else s
def load(p):
    raw = open(p, 'rb').read(); return json.loads(raw), raw
def dump(d, raw, p):
    out = json.dumps(d, ensure_ascii=False, separators=(',', ':')).encode()
    if raw.endswith(b'\n') and not out.endswith(b'\n'): out += b'\n'
    open(p, 'wb').write(out)
def main(repo):
    st = {'works':0,'shard_t':0,'cred_title':0,'cred_role':0,'tags':0,'roles':0,'rc_keys':0,'files':0}
    p = os.path.join(repo,'works.json'); d,raw = load(p); ch=0
    for r in d:
        if isinstance(r,list) and r and isinstance(r[0],str):
            n = fix(r[0])
            if n != r[0]: r[0]=n; ch+=1
    if ch: dump(d,raw,p); st['works']=ch; st['files']+=1
    for p in sorted(glob.glob(os.path.join(repo,'w-u*.json'))):
        d,raw = load(p); ch=0
        for k,v in d.items():
            if isinstance(v,dict) and isinstance(v.get('t'),str):
                n = fix(v['t'])
                if n != v['t']: v['t']=n; ch+=1
        if ch: dump(d,raw,p); st['shard_t']+=ch; st['files']+=1
    for p in sorted(glob.glob(os.path.join(repo,'data[0-9]*.json'))):
        d,raw = load(p); ch=0; ch2=0; ch3=0
        for person in d.get('people',[]):
            for row in (person.get('credits') or []):
                if isinstance(row,list) and len(row)>1 and isinstance(row[1],str):
                    n=fix(row[1])
                    if n!=row[1]: row[1]=n; ch+=1
                if isinstance(row,list) and len(row)>3 and isinstance(row[3],str):
                    n=fix(row[3])
                    if n!=row[3]: row[3]=n; ch2+=1
            tags = person.get('tags')
            if isinstance(tags,list):
                for i,t in enumerate(tags):
                    if isinstance(t,str):
                        n=fix(t)
                        if n!=t: tags[i]=n; ch3+=1
        if ch or ch2 or ch3:
            dump(d,raw,p); st['cred_title']+=ch; st['cred_role']+=ch2; st['tags']+=ch3; st['files']+=1
    p = os.path.join(repo,'wroles.json'); d,raw = load(p); ch=0
    roles = d.get('roles') if isinstance(d,dict) else None
    if isinstance(roles,list):
        for i,r in enumerate(roles):
            if isinstance(r,str):
                n=fix(r)
                if n!=r: roles[i]=n; ch+=1
    if ch: dump(d,raw,p); st['roles']=ch; st['files']+=1
    for p in sorted(glob.glob(os.path.join(repo,'index[0-9]*.json'))):
        d,raw = load(p); ch=0; chk=0
        for person in d.get('people',[]):
            tags = person.get('tags')
            if isinstance(tags,list):
                for i,t in enumerate(tags):
                    if isinstance(t,str):
                        n=fix(t)
                        if n!=t: tags[i]=n; ch+=1
            rc = person.get('rc')
            if isinstance(rc,dict):
                new={}; hit=0
                for k,v in rc.items():
                    nk = fix(k)
                    if nk!=k: hit+=1
                    new[nk]=v
                if hit: person['rc']=new; chk+=hit
        if ch or chk:
            dump(d,raw,p); st['tags']+=ch; st['rc_keys']+=chk; st['files']+=1
    print(json.dumps(st,ensure_ascii=False))
if __name__=='__main__':
    main(sys.argv[1] if len(sys.argv)>1 else '.')
