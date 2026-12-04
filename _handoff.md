# Screen Index - internal handoff (not part of the site)

Updated: 4 Dec 2026, 09:10 EET

## Live state
- 7,218 people, 107,573 credits, 76 shards (data1..data76).
- Index split into 9 parts (index.json..index9.json) listed in indexparts.json.
- _meta.json: {v:2,f:["id","nat"],people:[[id,nat],...]}, 7,218 rows.
- Departments live: إخراج 2,131, تصوير 1,246, ديكور 844, موسيقى 817, مونتاج 800,
  صوت 589, ماكياج 577, كتابة 168, إنتاج 30, ملابس 7, جرافيكس 2.
- KNOWN ISSUE: makeup department is spelled twice - "مكياج" (7 old records in
  data1/data5/data9/data11/data12 + index.json) and "ماكياج" (577 new, elCinema spelling).
  Plan: unify on "ماكياج" by editing those 5 shards + index.json.

## Growth source and parsers (workspace box, /tmp)
- Index: https://elcinema.com/index/person/nationality/?page=N (25/page, 1,055 pages),
  cached at /tmp/egidx/rows.jsonl (id,name,nat,dept,bd). Crawler: /tmp/egidx_crawl.py.
- Filmography: /elcinema.com/person/<id>/filmography -> /tmp/fg_<dept>/<id>.html.
  Crawler: /tmp/fg_crawl.py <ids.json> <outdir> <seconds> (3 threads).
- Record builder: /tmp/build_decor.py <ids.json> <indir-suffix> <out.json>
  (needs /tmp/ar.py for the role key/canonical vocabulary). Drops theatre (مسرحية)
  credits and people left with none.
- Index/shard packer: /tmp/mk.py (entry()) + /tmp/main5.py pattern: shard the batch
  under 262,145 bytes each, one new index part per batch, update shards.json,
  indexparts.json, _meta.json from the LIVE copies (curl raw first).

## Role titles
Canonical = existing tag in the corpus whose loose key matches (strip ال per word,
unify أإآ->ا, ى->ي, ة->ه, drop quotes and " - qualifier"). Unmatched roles fall back
to the cleaned raw text. "مساعد مخرج" and "مخرج مساعد" stay separate until Reda decides.
Reda's record (id reda-ezawy) is never touched.

## Deploy tooling (tools box)
- /tmp/put5.sh <file> <message> [new|edit]: github.com web editor via cloud browser
  (config-a is signed in). Reads /tmp/deploy2/<file>. Needs ~25s per file; the editor
  needs ~4s after navigate before form-input, and ~5s after "Commit changes..." before
  the dialog refs exist.
- Verify after each batch: fetch raw.githubusercontent.com/<repo>/main/<file> and compare
  parsed JSON to the local copy, then check https://screenindex.github.io/indexparts.json
  plus each part (Pages takes 2-5 min to rebuild).
- Never use github.com/.../upload/main (renames files with numeric prefixes).

## Next departments (elCinema index counts, minus what is live)
ملابس 403, إنتاج 2,354, تأليف 2,204, توزيع 181, أدوار متعددة 177, جرافيكس 175,
كاستينج 150, فوتوغرافيا 124, معمل 113, دعاية 53, دوبلير 53, دبلجة 4.
Sizes seen so far: decor 369 people -> 285 KB, makeup 577 -> 723 KB (4 shards).
A 35-min run fits roughly one department of 400-600 people end to end.
