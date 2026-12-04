# Screen Index — handoff note (internal)

This file starts with `_` and is therefore not published by GitHub Pages (Jekyll). It is for whoever maintains the data next.

## What the site is
Arabic RTL directory of Egyptian cinema/TV crew. Static site on GitHub Pages, repo `screenindex/screenindex.github.io`, branch `main`, root.

## Data model
- `index.json` — `{people:[...]}`. One row per person: `id, name, dept, tags, n, rc, s (shard file), last, rec, ty, dy?, en?, photo?`.
- `dataN.json` — `{people:[...]}` full records: `id, name, dept, tags, info[[label,value]], credits[[year,title,type,role]], photo?, photo_credit?, intro?`. Shards stay under 150 KB each; `shards.json` lists them in order.
- `_meta.json` — internal provenance, keyed by person `id` (never by name): `{n: name, nat: 'wd'|'egprod'|'manual', src: 'elcinema', photo_src?: 'commons'|'repo'}`.
  - `nat: wd` = personal nationality verified on Wikidata (P27 includes Egypt).
  - `nat: egprod` = no Wikidata nationality; qualifies because every credit is an Egyptian production (elCinema work country includes `eg`) and none is foreign-only.
- Person ids are elCinema person ids (except Reda's page, `reda-ezawy`). Always key by `id`; two different people can share a name.

## Rules (from Reda)
- Egyptians only (either nationality source above). No actors, no companies. Cinema/TV only; theatre dropped; radio under أخرى.
- Titles, years, types and roles come from elCinema only. No bios copied. Wikidata birth/death/place/nationality allowed.
- Photos only free-licensed (Commons), with a credit line under the photo. Never from elCinema or news sites.
- No source lines anywhere. Palette D is final. No assistant notes inside site files.
- Reda's page: tags only مخرج and مخرج منفذ; do not change his page or tags.
- Deceased people are never "active"; activity caps at the current year; future years show "(قادم)".

## Pipeline (scripts live in the agent's /tmp, not in the repo)
1. Candidate pool: Wikidata `P3136` (elCinema id) + `P27` Egypt → ~2,835 people. This pool is essentially exhausted (about 1,000 crawled; the rest are actors).
2. Beyond Wikidata: `/index/work/country/eg?page=N` lists Egyptian works (50/page, newest first). `/work/<id>/cast/` gives the full crew with roles and person ids. `/person/<id>/filmography` gives that person's credits. `/work/<id>/` shows the work's countries as `/index/work/country/<cc>` links.
3. Eligibility for `egprod`: every work in the person's filmography lists `eg` among its countries (co-productions count); any work without `eg` disqualifies.
4. Build a shard, append to `shards.json`, regenerate `index.json`, deploy.

## Deploy
Edit files through the GitHub web editor with the cloud browser. The token is in the vault as "Screen Index admin token (GitHub, repo contents)". After a Pages deploy (~45 s), verify with `curl https://screenindex.github.io/index.json`. `admin.html` can also save a person and upload a photo (`photos/<id>.jpg`, resized to 400x500).

## Known gaps
- Wikidata growth is exhausted; new people come from the work/cast route, which needs a country check per work (slow, ~1.1 s per request, kept polite).
- Executive directors (مخرج منفذ) are the thinnest role: 14 of 631 as of this note.
- Earlier batches deduplicated by name; a few same-name people may have been skipped and could be re-checked by id.
