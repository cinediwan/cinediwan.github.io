# Screen Index - internal handoff (not part of the site)

Updated: 4 Dec 2026, 06:40 EET

## Live state
- 851 people, 32,742 credits, 20 shards (data1..data20), 82 photos.
- Role page مخرج منفذ: 32 people (role.html?r=مخرج%20منفذ).
- _meta.json holds one record per live person keyed by elCinema person id:
  nat = wd (Wikidata nationality) or elcinema (elCinema nationality index) or egprod;
  src = elcinema; photo_src when a free-licensed Commons photo is used.

## Growth source (new, works)
elCinema publishes a persons index by nationality:
  https://elcinema.com/index/person/nationality/?page=N   (25 people/page, 1055 pages)
Each row gives person id, name, nationality, department (القسم), birth date, thumbnail.
- Crawled all 1055 pages: 26,192 Egyptians, 13,179 in non-actor departments.
- Filmography: https://elcinema.com/person/<id>/filmography (sections per role).
- Parsers: /tmp/build8.py (filmography -> person record), /tmp/idx.py (index.json from shards).
- Index rows cached in /tmp/egidx/rows.jsonl (workspace box).

## Deployed this round
- Section الإخراج: crawled 1,984 filmographies, built 1,894 records.
- 220 of them are live (data19.json + data20.json, index rebuilt, _meta updated).

## Pending
- 1,674 built director records sit in /tmp/rest_new.json (workspace box), ready to shard.

## Blocker before the next batch
index.json is 244 KB and the GitHub web edit form accepts at most 262,145 bytes.
To grow past ~860 people: split the index into 3 parts (index.json, index2.json, index3.json)
and patch every reader:
  - index.html, person.html, role.html: replace the single fetch with a Promise.all over the 3 files
    and concat .people.
  - admin.html: getFile/putFile for index.json only. It must load all 3 and write all 3 back,
    otherwise an admin save silently truncates the index to part 1.

## Deploy tooling
- /tmp/put2.sh (tools box): put new|edit <file> via /new/main?filename= and /edit/main/.
  Reads file content from /downloads/p/v3/<file> with --value-file; hard limit 262,145 bytes.
- Do NOT use github.com/.../upload/main: it renames every file with a numeric prefix
  (1-data19.json, 2-data20.json ...), which happened once and needed 21 deletions.
- Delete a file: /delete/main/<name>, click "Commit changes...", then the dialog button.

## Still to cover (Reda wants all crew, all eras)
Departments left in the index: تصوير 1,219, إنتاج 2,324, تأليف 2,039, ديكور 870, مونتاج 785,
موسيقى 748, صوت 598, ماكياج 582, ملابس 396, and the small ones (توزيع، جرافيكس، كاستينج،
فوتوغرافيا، معمل، دوبلير، دعاية، دبلجة).
