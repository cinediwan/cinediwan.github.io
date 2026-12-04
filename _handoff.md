# Screen Index - internal handoff (not part of the site)

Updated: 4 Dec 2026, 07:40 EET

## Live state
- 4,511 people, 71,783 credits, 53 shards (data1..data53).
- Index split into 6 parts (index.json..index6.json) listed in indexparts.json.
- _meta.json is compact now: {v,f:[id,name,nat,src],people:[[...]]}, 4,511 rows, ~258 KB.
- Departments live: إخراج (1,894), تصوير (1,204), مونتاج (782) plus the original 631.

## Role titles are normalised
Canonical form = no "ال" prefix, no spelling variants. Rule used: group roles by a loose key
(strip ال, drop spaces, ى->ي), canonical = ال-stripped form of the most frequent variant.
1,200+ variants merged, ~15,800 credits changed.
IMPORTANT: "مساعد مخرج" and "مخرج مساعد" are deliberately NOT merged (Reda is still deciding).
Reda's own record (id reda-ezawy) is excluded from normalisation - never touch it.

## add.html
Self-submission requires email + mobile (validated). "إرسال الطلب بالبريد" opens mailto:
redaezawy@gmail.com with the request text including the contact lines marked internal.
Contacts are never stored in site data.

## Growth source
https://elcinema.com/index/person/nationality/?page=N (25/page, 1,055 pages) - 26,192 Egyptians
with department + birth date. Filmography: /elcinema.com/person/<id>/filmography.
Parsers: /tmp/build8.py (filmography -> record), /tmp/idx.py (index from shards).
Cached index rows: /tmp/egidx/rows.jsonl. Per-department id lists: /tmp/ids_<dept>.txt.

## Next departments (candidate counts after existing)
موسيقى 748, صوت 598, ديكور 870, ماكياج 582, ملابس 396, إنتاج 2,324, تأليف 2,039,
plus توزيع/جرافيكس/كاستينج/فوتوغرافيا/معمل/دوبلير/دعاية/دبلجة.

## Deploy tooling
- /tmp/put2.sh (tools box): put new|edit <file>; reads /downloads/p/v3/<file>; 262,145-byte cap.
- Batch size that fits a 35-min run: ~800 new people (7 shards) + 6 index parts.
- Never use github.com/.../upload/main (renames files with numeric prefixes).
- Delete a file: /delete/main/<name>, "Commit changes...", then the dialog button.
- Remember: every bash call needs its box (tools vs workspace).
