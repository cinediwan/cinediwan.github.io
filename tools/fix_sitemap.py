#!/usr/bin/env python3
"""Close truncated sitemaps and drop stray upload copies."""
import glob, os, sys
import xml.dom.minidom as md

root = sys.argv[1] if len(sys.argv) > 1 else '.'
for f in sorted(glob.glob(os.path.join(root, 'sitemap-*.xml'))):
    s = open(f, encoding='utf-8').read()
    if s.rstrip().endswith('</urlset>'):
        print('ok already closed:', f)
    else:
        s = s.rstrip() + '\n</urlset>\n'
        open(f, 'w', encoding='utf-8').write(s)
        print('closed:', f)
    try:
        md.parseString(open(f, encoding='utf-8').read())
        print('  valid xml:', f)
    except Exception as e:
        print('  INVALID:', f, e)

for f in sorted(glob.glob(os.path.join(root, '[0-9]-sitemap-*.xml'))):
    os.remove(f)
    print('removed stray:', f)
