import pathlib, re, sys
NEW = "سينما ديوان: دليل صنّاع السينما والدراما المصرية، ملفات المخرجين والمؤلفين والممثلين وأعمالهم، وبحث سريع في آلاف الأسماء والأفلام والمسلسلات."
p = pathlib.Path('index.html')
s = p.read_text(encoding='utf-8')
print('description length:', len(NEW))
for attr in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
    pat = r'(<meta ' + re.escape(attr) + r' content=")[^"]*(")'
    s, n = re.subn(pat, lambda m: m.group(1) + NEW + m.group(2), s)
    print(attr, 'replacements:', n)
    if n != 1:
        sys.exit('expected exactly one %s tag' % attr)
p.write_text(s, encoding='utf-8')
print('written')
