#!/usr/bin/env python3
"""Light text on the dark table header (table.wtbl th) in generated /p/ pages."""
import glob, os, sys

OLD = 'table.wtbl th{text-align:right;font-weight:600;font-size:12.5px;color:#5A6474;'
NEW = 'table.wtbl th{text-align:right;font-weight:600;font-size:12.5px;color:#FFF6EA;'

def main():
    root = sys.argv[1] if len(sys.argv) > 1 else '.'
    changed = missing = 0
    for f in glob.glob(os.path.join(root, 'p', '*.html')):
        with open(f, encoding='utf-8') as fh:
            s = fh.read()
        if OLD in s:
            with open(f, 'w', encoding='utf-8') as fh:
                fh.write(s.replace(OLD, NEW))
            changed += 1
        elif NEW not in s:
            missing += 1
    print('pages changed: %d, no rule found: %d' % (changed, missing))
    gen = os.path.join(root, 'tools', 'gen_people.py')
    if os.path.exists(gen):
        s = open(gen, encoding='utf-8').read()
        if OLD in s:
            open(gen, 'w', encoding='utf-8').write(s.replace(OLD, NEW))
            print('gen_people.py patched')

if __name__ == '__main__':
    main()
