#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cine Diwan publish gate (#38).
Pre-publish:  --repo DIR --base REF | --files a.json b.json | --all
Post-publish: --repo DIR --live --manifest m.json [--spot URL::marker ...]
"""
import argparse, hashlib, json, os, re, subprocess, sys, time, urllib.request, urllib.error
import xml.etree.ElementTree as ET

AR = re.compile(r'[\u0621-\u064A]')

def AK(s):
    s = str(s or '')
    s = re.sub(r'[\u064B-\u0652\u0640]', '', s)
    s = re.sub(r'^\s+', '', s)
    s = re.sub(r'^ال(?=\S)', '', s)
    s = re.sub(r'^ال\s+', '', s)
    for a, b in (('\u0623','\u0627'),('\u0625','\u0627'),('\u0622','\u0627'),('\u0671','\u0627'),
                 ('\u0649','\u064A'),('\u0629','\u0647'),('\u0624','\u0648'),('\u0626','\u064A')):
        s = s.replace(a, b)
    return s

def shard_of(key):
    letter = AK(key.split('|')[0])[:1]
    if not letter or not AR.match(letter):
        return 'w-uzz.json'
    return 'w-u' + ('0000' + format(ord(letter), 'x'))[-4:] + '.json'

def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()

class R:
    def __init__(self): self.fail=[]; self.warn=[]; self.ok=0; self.notes=[]
    def bad(self,m): self.fail.append(m)
    def warn_(self,m): self.warn.append(m)
    def good(self): self.ok+=1

def load_json(path, r, label=None):
    try:
        with open(path, encoding='utf-8') as f: return json.load(f)
    except Exception as e:
        r.bad('PARSE %s: %s' % (label or path, e)); return None

SHARD_RE = r'w-u(?:[0-9a-f]{4}|zz)\.json'

def shard_files(repo):
    return sorted(f for f in os.listdir(repo) if re.fullmatch(SHARD_RE, f))

def check_shard(repo, fn, r):
    d = load_json(os.path.join(repo, fn), r, fn)
    if d is None: return None
    if not isinstance(d, dict):
        r.bad('SHAPE %s: %s, expected object' % (fn, type(d).__name__)); return None
    seen=set()
    for k in d:
        if k in seen: r.bad('DUPKEY %s: %s' % (fn, k))
        seen.add(k)
        want = shard_of(k)
        if want != fn: r.bad('ROUTE %s: key "%s" belongs to %s' % (fn, k, want))
    r.good(); return d

def full_check(repo, r):
    shards = shard_files(repo)
    if not shards: r.bad('NO SHARDS in %s' % repo); return {}
    index={}; data={}
    for fn in shards:
        d = check_shard(repo, fn, r)
        if d is None: continue
        data[fn]=d
        for k in d:
            if k in index: r.bad('CROSSSHARD "%s" in %s and %s' % (k, index[k], fn))
            index[k]=fn
    wj = load_json(os.path.join(repo,'works.json'), r, 'works.json')
    if isinstance(wj, list):
        keys=[]
        for x in wj:
            if isinstance(x, dict) and x.get('key'): keys.append(x['key'])
            elif isinstance(x, (list, tuple)) and len(x) >= 5 and isinstance(x[4], str): keys.append(x[4])
    elif isinstance(wj, dict):
        keys=list(wj)
    else:
        keys=[]
    if wj is not None:
        r.notes.append('works.json entries: %d | shard keys: %d' % (len(keys), len(index)))
        missing=[k for k in keys if k not in index]
        if missing: r.bad('WORKSJSON %d key(s) in no shard, first 5: %s' % (len(missing), missing[:5]))
        else: r.good()
        orphan=[k for k in index if k not in set(keys)]
        if orphan: r.warn_('%d shard key(s) not in works.json, first 5: %s' % (len(orphan), orphan[:5]))
    return data

SITEMAP_RE = re.compile(r'sitemap[^/]*\.xml$')

def sitemap_files(repo, files=None):
    if files is not None:
        return sorted(f for f in files if SITEMAP_RE.match(os.path.basename(f)))
    return sorted(f for f in os.listdir(repo) if SITEMAP_RE.match(f))

def check_sitemap(repo, fn, r):
    p = os.path.join(repo, fn)
    if not os.path.isfile(p):
        r.bad('SITEMAP %s: missing on disk' % fn); return
    raw = open(p, 'rb').read()
    if not raw.strip():
        r.bad('SITEMAP %s: empty file' % fn); return
    tail = raw.rstrip()[-400:].decode('utf-8', 'replace')
    root = None
    try:
        root = ET.fromstring(raw)
    except ET.ParseError as e:
        r.bad('SITEMAP %s: XML parse error: %s' % (fn, e))
    tag = root.tag.split('}')[-1] if root is not None else None
    if tag not in ('urlset', 'sitemapindex'):
        if root is not None:
            r.bad('SITEMAP %s: root <%s>, expected <urlset> or <sitemapindex>' % (fn, tag))
        elif '</urlset>' not in tail and '</sitemapindex>' not in tail:
            r.bad('SITEMAP %s: no closing tag (file truncated)' % fn)
        return
    close = '</%s>' % tag
    if close not in tail:
        r.bad('SITEMAP %s: missing closing %s (file truncated)' % (fn, close))
    locs = [e.text.strip() for e in root.iter()
            if e.tag.split('}')[-1] == 'loc' and e.text and e.text.strip()]
    if not locs:
        r.bad('SITEMAP %s: no <loc> entries' % fn); return
    dup = len(locs) - len(set(locs))
    if dup:
        r.warn_('SITEMAP %s: %d duplicate <loc>' % (fn, dup))
    r.good()
    r.notes.append('sitemap %s: <%s>, %d locs, XML well-formed' % (fn, tag, len(locs)))

def changed(repo, base):
    out=''
    for args in (['diff','--name-only',base,'HEAD'], ['diff','--name-only'], ['diff','--name-only','--cached']):
        try: out += subprocess.check_output(['git','-C',repo]+args, text=True)
        except subprocess.CalledProcessError as e: print('git diff failed: %s' % e); sys.exit(2)
    return sorted(set(x for x in out.split('\n') if x.strip()))

def manifest(repo, files, out):
    m={}
    for fn in files:
        p=os.path.join(repo,fn)
        if os.path.isfile(p): m[fn]={'sha256':sha(p),'bytes':os.path.getsize(p)}
    json.dump({'repo':repo,'at':time.strftime('%Y-%m-%dT%H:%M:%S%z'),'files':m}, open(out,'w',encoding='utf-8'), indent=1)
    return m

def fetch(url, timeout=30):
    req=urllib.request.Request(url, headers={'User-Agent':'cinediwan-gate/1'})
    with urllib.request.urlopen(req, timeout=timeout) as r: return r.status, r.read()

def live_check(man_path, spot, r):
    man=json.load(open(man_path, encoding='utf-8'))['files']; v=str(int(time.time()))
    for fn, meta in sorted(man.items()):
        raw='https://raw.githubusercontent.com/cinediwan/cinediwan.github.io/main/%s?v=%s' % (fn, v)
        try: st, body = fetch(raw)
        except urllib.error.HTTPError as e: r.bad('LIVE %s: raw HTTP %s' % (fn, e.code)); continue
        got=hashlib.sha256(body).hexdigest()
        if got != meta['sha256']:
            r.bad('LIVE %s: sha %s != local %s (%d vs %d B)' % (fn, got[:12], meta['sha256'][:12], len(body), meta['bytes']))
        else: r.good()
    for url, marker in spot:
        try: st, body = fetch(url + ('&' if '?' in url else '?') + 'v=' + v)
        except urllib.error.HTTPError as e: r.bad('SPOT %s: HTTP %s' % (url, e.code)); continue
        txt=body.decode('utf-8','replace')
        if marker and marker not in txt: r.bad('SPOT %s: marker %r missing' % (url, marker))
        else: r.good()

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--repo', default='.'); ap.add_argument('--base'); ap.add_argument('--files', nargs='*')
    ap.add_argument('--all', action='store_true'); ap.add_argument('--live', action='store_true')
    ap.add_argument('--manifest'); ap.add_argument('--spot', nargs='*', default=[])
    ap.add_argument('--sitemaps', action='store_true', help='also validate sitemap XML')
    a=ap.parse_args(); repo=os.path.abspath(a.repo); r=R()
    if a.live:
        if not a.manifest: print('--live needs --manifest'); sys.exit(2)
        spot=[tuple(s.split('::',1)) if '::' in s else (s,None) for s in a.spot]
        live_check(a.manifest, spot, r)
    else:
        if a.files: files=a.files
        elif a.base: files=changed(repo,a.base)
        elif a.all: files=['works.json']+shard_files(repo)+['indexparts.json']
        else: print('give --base, --files, --all or --live'); sys.exit(2)
        jsons=[f for f in files if f.endswith('.json')]
        for fn in jsons:
            p=os.path.join(repo,fn)
            if not os.path.isfile(p): r.bad('MISSING %s (changed, not on disk)' % fn); continue
            d=load_json(p,r,fn)
            if d is None: continue
            r.good()
        data=full_check(repo,r)
        sm = sitemap_files(repo) if (a.all or a.sitemaps) else sitemap_files(repo, files)
        for fn in sm:
            check_sitemap(repo, fn, r)
        if not sm:
            r.warn_('no sitemap XML in this change set')
        if a.manifest:
            m=manifest(repo,jsons,a.manifest)
            r.notes.append('manifest: %s (%d files)' % (a.manifest,len(m)))
        print('checked JSON: %d | shard keys total: %d' % (len(jsons), sum(len(v) for v in data.values())))
    print('PASS checks: %d' % r.ok)
    for n in r.notes: print('NOTE  '+n)
    for w in r.warn[:20]: print('WARN  '+w)
    for f in r.fail[:40]: print('FAIL  '+f)
    if len(r.fail)>40: print('FAIL  ... %d more' % (len(r.fail)-40))
    print('RESULT: %s' % ('FAIL' if r.fail else 'PASS'))
    sys.exit(1 if r.fail else 0)

if __name__=='__main__': main()
