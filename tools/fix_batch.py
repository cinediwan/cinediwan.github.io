#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""One-off batch: #pvside section-box colours + #40 work-key fix + sitemap URL fix."""
import json, re, os, sys, glob, io

CSS_BLOCK = """
/* section boxes (#pvside) — Reda's choice 2026-12-08: light fill, black text */
#pvside a{background:#E3C6CE;border-color:#C79AA6;color:#0E1520}
#pvside a small{color:#0E1520;font-weight:600}
#pvside a:hover{color:#0E1520}
#pvside a.on{background:#8E2A3E;color:#FFF6EA;border-color:#8E2A3E}
#pvside a.on small{color:#FFF6EA}
"""
OLD_KEY = 'ألوان|مسلسل'
NEW_KEY = 'الوان|مسلسل|1986'
SITEMAP_OLD = 'w=%D8%A3%D9%84%D9%88%D8%A7%D9%86%7C%D9%85%D8%B3%D9%84%D8%B3%D9%84'
SITEMAP_NEW = 'w=%D8%A7%D9%84%D9%88%D8%A7%D9%86%7C%D9%85%D8%B3%D9%84%D8%B3%D9%84%7C1986'

def load(p):
    raw = open(p, 'rb').read(); return json.loads(raw), raw
def dump(d, raw, p):
    out = json.dumps(d, ensure_ascii=False, separators=(',', ':')).encode()
    if raw.endswith(b'\n') and not out.endswith(b'\n'): out += b'\n'
    open(p, 'wb').write(out)

def main(repo):
    st = {}
    # 1) pv.css
    p = os.path.join(repo, 'pv.css')
    s = io.open(p, encoding='utf-8').read()
    if 'section boxes (#pvside)' not in s:
        io.open(p, 'a', encoding='utf-8').write(CSS_BLOCK); st['css'] = 'appended'
    else:
        st['css'] = 'already'
    # 2) bump pv.css?v=
    n = 0
    for f in glob.glob(os.path.join(repo, '*.html')):
        t = io.open(f, encoding='utf-8').read()
        t2 = re.sub(r'(href="pv\.css\?v=)(\d+)(")', lambda m: m.group(1) + '14' + m.group(3), t)
        if t2 != t: io.open(f, 'w', encoding='utf-8').write(t2); n += 1
    st['version_bumped'] = n
    # 3) works.json row key
    p = os.path.join(repo, 'works.json'); d, raw = load(p); ch = 0
    for r in d:
        if isinstance(r, list) and len(r) > 4 and r[4] == OLD_KEY:
            r[4] = NEW_KEY; ch += 1
    if ch: dump(d, raw, p)
    st['works_row'] = ch
    # 4) shard key rename
    p = os.path.join(repo, 'w-u0648.json'); d, raw = load(p); ch = 0
    if OLD_KEY in d and NEW_KEY not in d:
        newd = {}
        for k, v in d.items():
            newd[NEW_KEY if k == OLD_KEY else k] = v
        dump(newd, raw, p); ch = 1
    st['shard_rename'] = ch
    # 5) sitemap
    sm = 0
    for f in glob.glob(os.path.join(repo, 'sitemap*.xml')):
        t = io.open(f, encoding='utf-8').read()
        if SITEMAP_OLD in t:
            t2 = t.replace(SITEMAP_OLD, SITEMAP_NEW)
            io.open(f, 'w', encoding='utf-8').write(t2); sm += t.count(SITEMAP_OLD)
    st['sitemap_urls'] = sm
    print(json.dumps(st, ensure_ascii=False))

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '.')
