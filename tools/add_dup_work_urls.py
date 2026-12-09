#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Add the missing sitemap URLs for works whose key collides with another work.

Two different works can share the same name|type key. The site stores the second
one in the data shards under name|type|<year or 0000>, and work.html resolves that
third segment, so both works already have distinct pages. The sitemaps only list
the plain name|type URL, so the second work never appears in a sitemap. This
script appends the missing URL right after the plain one, in the sitemap file
that already holds that work.
"""
import json, os, re, sys, glob, urllib.parse, collections

ORIGIN = 'https://cinediwan.github.io/'
def enc(wid):
    return urllib.parse.quote(wid, safe='')

def main(repo='.'):
    repo = os.path.abspath(repo)
    works = json.load(open(os.path.join(repo, 'works.json'), encoding='utf-8'))
    byid = collections.defaultdict(list)
    for x in works:
        byid[x[4]].append(x)
    dups = {k: v for k, v in byid.items() if len(v) > 1}

    shard_keys = set()
    for f in glob.glob(os.path.join(repo, 'w-u*.json')):
        shard_keys.update(json.load(open(f, encoding='utf-8')).keys())

    want = {}
    for wid in dups:
        for k in shard_keys:
            if k.startswith(wid + '|'):
                suffix = k.split('|', 2)[2]
                if suffix:
                    want[wid + '|' + suffix] = wid
    if not want:
        print('no colliding works with a year suffix; nothing to do')
        return 0

    files = sorted(f for f in os.listdir(repo) if re.fullmatch(r'sitemap[^/]*\.xml', f))
    added, seen = 0, set()
    for fn in files:
        p = os.path.join(repo, fn)
        lines = open(p, encoding='utf-8').read().split('\n')
        out, changed = [], False
        for line in lines:
            out.append(line)
            m = re.search(r'<loc>' + re.escape(ORIGIN) + r'work\.html\?w=([^<]*)</loc>', line)
            if not m:
                continue
            plain = urllib.parse.unquote(m.group(1))
            for extra in [k for k in want if k.rsplit('|', 1)[0] == plain]:
                url = ORIGIN + 'work.html?w=' + enc(extra)
                if any(url in l for l in lines):
                    seen.add(extra); continue
                out.append('<url><loc>' + url + '</loc></url>')
                added += 1; seen.add(extra); changed = True
        if changed:
            open(p, 'w', encoding='utf-8').write('\n'.join(out))
            print('%s: +%d url' % (fn, len(out) - len(lines)))

    missing = [k for k in want if k not in seen]
    print('colliding works: %d | urls to add: %d | added: %d' % (len(dups), len(want), added))
    if missing:
        print('NOT PLACED (%d): %s' % (len(missing), missing[:10]))
        return 1
    return 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else '.'))
