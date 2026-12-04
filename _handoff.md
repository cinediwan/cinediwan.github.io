# Screen Index - internal handoff (not part of the site)

Updated: 4 Dec 2026, 06:50 EET

## Live state
- 2,525 people, 47,203 credits, 35 shards (data1..data35).
- Role page مخرج منفذ: 311 people (role.html?r=مخرج%20منفذ).
- _meta.json: one record per person keyed by elCinema person id.
  nat = wd (Wikidata) | elcinema (elCinema nationality index) | egprod;
  src = elcinema; photo_src when a free-licensed Commons photo is used.

## Index is now split in three files
index.json + index2.json + index3.json, each ~200-240 KB (the deploy tool caps a
single file at 262,145 bytes).
- index.html, person.html, role.html: fetch all three with Promise.all and concat .people.
- admin.html: load() reads all three; saveIndex() writes all three back in order,
  keeping the sha of each part in IDXPARTS.
- Never edit index.json alone: a part that loses entries loses those people from the site.

## Growth source
https://elcinema.com/index/person/nationality/?page=N  (25 people/page, 1,055 pages)
26,192 Egyptians with department + birth date; 13,179 in non-actor departments.
Filmography: https://elcinema.com/person/<id>/filmography
Parsers: /tmp/build8.py, /tmp/idx.py. Index rows cached at /tmp/egidx/rows.jsonl.

## Deployed so far
- Section الإخراج: 1,984 filmographies crawled -> 1,894 records, all live.

## Next
- Live-test the admin save path (admin.html saveIndex) with one no-change save.
- Continue with تصوير (1,219), إنتاج (2,324), تأليف (2,039), ديكور (870), مونتاج (785),
  موسيقى (748), صوت (598), ماكياج (582), ملابس (396) and the small departments.
- Records still to build: /tmp/rest_new.json is now consumed; rebuild from
  /tmp/egidx/rows.jsonl minus _meta.json ids.

## Deploy tooling
- /tmp/put2.sh (tools box): put new|edit <file>. Content read from /downloads/p/v3/<file>.
- Never use github.com/.../upload/main: it renames files with numeric prefixes.
- Delete a file: /delete/main/<name>, click "Commit changes...", then the dialog button.
