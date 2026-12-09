import re, sys, pathlib

def must(cond, msg):
    if not cond:
        sys.exit('FAIL: ' + msg)

# 1) Mohamed Nayer's credit year for the work: 2027 -> 2026 (two rows: author, director)
p = pathlib.Path('data82.json'); s = p.read_text(encoding='utf-8')
for role in ('مؤلف', 'مخرج'):
    old = '["2027","أحلام سلطان المنسي","فيلم","%s"]' % role
    new = '["2026","أحلام سلطان المنسي","فيلم","%s"]' % role
    must(s.count(old) == 1, 'credit row not found once: ' + role)
    s = s.replace(old, new)
p.write_text(s, encoding='utf-8')
print('data82.json: 2 credit rows set to 2026')

# 2) his static profile page: the two rendered rows for the same work
p = pathlib.Path('p/1101325.html'); s = p.read_text(encoding='utf-8')
pat = re.compile(r'(<tr><td>)2027(</td><td>أحلام سلطان المنسي <span[^>]*>)\(2027\)(</span></td><td>فيلم</td></tr>)')
s, n = pat.subn(lambda m: m.group(1) + '2026' + m.group(2) + '(2026)' + m.group(3), s)
must(n == 2, 'expected 2 rows on p/1101325.html, got %d' % n)
p.write_text(s, encoding='utf-8')
print('p/1101325.html: %d rows set to 2026' % n)

# 3) static work page: wrong person id + the year rule sentence
p = pathlib.Path('work-ahlam-sultan-elmansi.html'); s = p.read_text(encoding='utf-8')
must(s.count('person.html?id=1002964') == 2, 'expected 2 wrong ids')
s = s.replace('person.html?id=1002964', 'person.html?id=1101325')
old_rule = 'سنة العمل في العنوان هي أحدث سنة مسجلة عند أي صانع من طاقمه، والعمل بيتجمع باسمه بعد توحيد بسيط في الكتابة'
new_rule = 'سنة العمل في العنوان هي السنة المعتمدة للعمل في الدليل، وهي نفس السنة المسجلة عند كل صانع من طاقمه، والعمل بيتجمع باسمه بعد توحيد بسيط في الكتابة'
must(s.count(old_rule) == 1, 'year rule sentence not found once')
s = s.replace(old_rule, new_rule)
p.write_text(s, encoding='utf-8')
print('work-ahlam-sultan-elmansi.html: 2 links fixed, rule sentence updated')
