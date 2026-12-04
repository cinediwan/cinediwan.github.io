# Screen Index - internal handoff (not part of the site)

Updated: 4 Dec 2026, 13:15 EET

## Live state
- 5,070 people, about 105,790 credits (4 Dec 2026, 13:15).
- Listing rule (Reda, 4 Dec 12:53): at least 5 works, except anyone with a credit from 2010 or later stays listed
  even with fewer than 5. 1,387 such people were restored from git history (commit 63d0cc8) into data80/81.json and index11/12.json.
- Archive rule (Reda, 4 Dec 12:54): last credit before 2006 or a recorded death date (field dy). Set in people.html and index.html
  (p.last<2006). 299 people with last credit 2000-2005 moved from sections to the archive.
- Site: index.html = home (hero, 8 section cards with featured names). people.html = directory
  (?fam=<dir|cam|edt|snd|art|wrt|prd|arc>, ?q=). person.html = person page. role.html, add.html, admin.html.
- Index split into 12 parts (index.json..index12.json) listed in indexparts.json. Shards: data1..data81
  (listed in shards.json). Entry field "s" = shard file.
- _meta.json: {v:2,f:["id","nat"],people:[[id,nat],...]}, 5,070 rows.
- Sections (expected): الإخراج 1,180, التصوير 590, المونتاج 377, الصوت والموسيقى 579, الفنون 715, الكتابة 52,
  الإنتاج 18, أرشيف الرواد 1,559.

## Rules (from Reda)
- Egyptian works are the criterion, not nationality. No actors, no companies, no theatre except his own page.
- Titles, years, types, roles from elCinema only. Photos only free-licensed with credit.
- Archive (أرشيف الرواد): last credit before 2006 or a death date in data (field dy); cutoff is 2006 since 4 Dec 12:54. Featured archive
  entries use field af (1 = first). Featured people (field featured) have no recorded death and last credit 2000+.
- Active = last credit 2020+, internal only, no badge. No deceased markers. Credits after 2026 show (قادم).
- Never merge or delete role titles; original titles stay on every card, unification is at section level only (Reda, 4 Dec). Reda's page (reda-ezawy) is not edited.
- Single-file cap 262,145 bytes. Deploy through the GitHub web editor only.

- No visible label, badge, star, heading or explanatory text about "featured" (مميز) anywhere on the site (Reda, 4 Dec 12:51).
  The featured order itself stays (featured people first in section pages and on home cards), unlabeled.
  No text addressed to the assistant in any site page.

## Growth
- Source: elCinema index and filmography pages, crawled politely. New people need 5+ works, or a credit from 2010+, to be added.
- Unpublished small departments and the production and writing departments still have missing people.

## Deploy notes
- The 4 Dec swap is complete: index.html is the new home, people.html the directory, and the old
  directory page was replaced. Preview files index-new.html and people-new.html are leftovers (can be deleted).
- Commits trigger a Pages build each. Group edits in few commits when possible.
- Files 1-index-style-a/b/c.html were uploaded by someone else (not by the deploy); they are not linked from the site.

## Pending (not done)
- Research list: non-Egyptian crew who have Egyptian works (name, section, count of Egyptian works, source). Research only, no records without Reda's review.
- Growth: small departments (about 1,000 people), production and writing departments. Only people with 5+ works (or a credit from 2010+) are added.
- Cleanup: delete the unused preview files index-new.html and people-new.html (optional).
- Wikidata-based death checks for archive and featured people when new data arrives.
- Deploy: GitHub web editor, one commit per file; group edits to avoid many Pages builds.

## Update 4 Dec 13:45 (preview state, not yet on official site)
- Preview (pv-index.html, pv-people.html, pv-person.html, pv.css v=5) is not approved yet; official site still uses the 2006 archive rule.
- Preview archive rule: last credit before 2010, or a death year (dy). Listing: 5+ works, except anyone with a 2010+ credit.
- Preview section order: إخراج, تصوير, إنتاج, مونتاج, صوت وموسيقى, فنون, كتابة, أرشيف الرواد. Names: parenthetical aliases dropped, "/" variants split (longest shown, rest in an also-known line), HTML entities decoded.
- Mobile: section bar is a 3-column grid showing all sections, not sticky.
- Deleted at Reda's explicit order (4 Dec): id 1058442 (بندق شحاتة), removed from data and index; record kept in _excluded.json (not served). Never re-add in crawls.
- id 1055691 (non-person "منوعات / أسطوانات / منتخبات عالمية") hidden in the preview only (filter in pv pages); official site unchanged. Also in _excluded.json.
- Crawl (ب): research only, results stay with Reda until approved.

## Update 4 Dec 17:45
- Official index.html now opens with the cover hero from pv-cover-4 (Reda approved, relayed by main): 24-photo collage (file 1-cover.jpg, 321 KB, the web upload added the "1-" prefix), title "الأسماء خلف ذاكرة السينما", sources strip at the bottom (Wikimedia Commons licenses and elCinema pages). Cover CSS is scoped under .cv inside index.html. Old stats hero, search and section cards follow below unchanged. Do not crop photos to hide watermarks.
- Deleted at Reda's order, kept in _excluded.json: 1058442, 1111363 and seven more from the 4 Dec review (1013976, 1091177, 1050654, 2014447, 2124454, 1993055, 2074101). Placeholder birth years (2000/1901) removed from 8 profiles with no source.
- Photos for all makers: planning only so far (elCinema photo per person id, source credit and link per photo, letter avatar when none). Nothing on the official site yet.

## Update 4 Dec 18:00 (site-wide Style A)
- Whole official site now uses Style A (ivory #f5f0e6, ink, maroon #7a1f2b, Amiri + IBM Plex Sans Arabic, Playfair logo) per Reda's approval relayed by main: home (cover + stats + search + section cards), directory (people.html with side section list, mobile bottom sheet, load-more), person pages, role.html, add.html, admin.html. The blue and gold look is gone.
- The preview rules are now live: archive (أرشيف الرواد) = last credit before 2010 or a death date; listing 5+ works or any 2010+ credit; section order إخراج, تصوير, إنتاج, مونتاج, صوت وموسيقى, فنون, كتابة, أرشيف الرواد; alias cleanup on names; records 1055691 and 2233842 hidden (pages filter them).
- Shared stylesheet: pv.css (v=8) layered over style.css and site.css. The pv-*.html preview pages still exist and use the same CSS.
- reda-ezawy page data was not edited.

## Update 4 Dec 18:50 (non-makers removed, nationality, photos)
- Counts now: 4969 makers total. إخراج 1033, تصوير 540, إنتاج 37, مونتاج 334, صوت وموسيقى 435, فنون 752, كتابة 48, أرشيف الرواد 1790. Hidden pages: 1055691, 2233842.
- Rule from Reda: makers only. Singers, actors and performers are not makers. Deleted at his explicit order (4 Dec 18:20 to 18:40) and recorded in _excluded.json (100 records, never re-add in crawls): 55 pure performers, 24 singers with minor crew-like credits, plus تامر حسني, تامر عاشور (the singer), محمد عدوية, سامي علي, طارق فؤاد, حسام حبيب (the musician), محمد محيي (the musician), أحمد الكحلاوي, مسار إجباري, ويجز, بلاك تيما.
- Kept by Reda's decision: composers and music directors who also sang (فريد الأطرش, سيد مكاوي and others), lyricists, instrumentalists and orchestra leaders, محمد ناجي كوستا. Same-name crew (حسام حبيب the cinematographer, محمد محيي the assistant director, تامر عاشور the camera operator) are untouched. No more deletions without Reda.
- Crawls must skip ids in _excluded.json and must not add people whose only role is singing or acting.
- Nationality: every Egyptian maker shows "مصري" only (NAT() normalizer in person.html); others keep one clear form.
- Photos: elCinema photos are banned. The old cover with elCinema images was replaced by 1-coverc.jpg (12 Commons PD/CC0 portraits) and the footer "مصادر الصور" strip was removed, with no source named. Old covers remain in git history only. No photos are published on person pages. Only free images from Wikimedia Commons or Wikipedia, matched by Wikidata elCinema ID (P3136) or exact name plus birth year; no cropping, no Getty; letter avatar otherwise. A 27-person preview is at pv-photos.html, awaiting Reda's approval. Do not publish before it.
- Files deleted from the repo: 1-cover.jpg, pv-cover-1 to 4, index-style-a/b/c.

## Update 4 Dec 2026 (evening)
- Featured concept removed. Everything sorted alphabetically (Arabic, diacritics and leading "ال" ignored, non-Arabic last).
- Profile photos: processed tiles (warm tone, horizontal flip except images with text, 3:4 frame, no crop) in sprites `N-phKK.jpg` (N=K+1, 40 tiles each, 8 columns). `photos.json` maps person id to [K, tileIndex]. person.html reads it; people with no entry show the letter placeholder. Photos with a visible watermark are excluded (letter placeholder). 3 Commons photos were not processed (rate limit) and still use the raw Commons link.
- Photos are on person pages only. Cards in people/index/role still show letters (next step).
- Old preview files (pv-*, index-new, people-new) deleted. pv.css stays.
- Pending: add the 784 crawl makers under the rules (real makers, nationality مصري, archive if last credit before 2010 or death, alphabetical, exclusions in _excluded.json); continue crawling sections not covered; regenerate photos for new makers.

## Update 2026-12-04 (night)
- Cover: 21 faces, 3 rows of 7, image 1-covers.jpg (1600x1350). index.html: mobile margin-top calc(84.375vw+12px); desktop hero center/100% auto, min-height max(640px,84.375vw). Old cover files (1-coverc/e/f/g/h.jpg, 2-coverd.jpg) are unused.
- Photo credit: no credit line under photos. Commons photos carry a tiny faint footer line on person.html (photographer and license only).
- Crawl makers: 571 new makers deployed (data82-84.json, index13.json, listed in indexparts.json). Rejected ids (companies, actors) are in the crawl rejects list, not in the repo. Total now 5540.
- Section counts: إخراج 1064, تصوير 545, إنتاج 291, مونتاج 343, صوت وموسيقى 437, فنون 761, كتابة 291, أرشيف الرواد 1808.
- New-maker photos: sheets 1-ph56.jpg to 12-ph67.jpg (8x5 tiles), mapped in photos.json as ["N-phKK.jpg", tile]. 447 photos; 124 makers keep the letter (blank image, or elCinema watermark, or not a face).
- Still pending: Commons photos 1095649, 1100299, 2008602 not yet processed; the first 120 crawl entries had no photo link at crawl time (backfill was partial).

## Update 2026-12-04 (late night)
- Home hero text (Reda): headline «الرواد / والمبدعين» (joined و, on two lines), subline «دليل الصناع في السينما والدراما». Replaced «الأسماء خلف ذاكرة السينما» and «رواد صنعوا السينما المصرية من خلف الكاميرا.». Then, at Reda's order, the hero kicker «خلف الكاميرا» was removed entirely (element deleted, not hidden): the hero now goes header → h1 → lede → button, block still vertically centred. Design, fonts, colors, cover unchanged.
- Directory order (Reda): role tier order, alphabetical Arabic inside each tier: main roles (مخرج, مدير تصوير, ...) first, then executive (منفذ, مشرف), then all assistants. A person with several roles is placed by his highest tier. Applies to every section. Never order by works count. Implemented in people.html.
- Deleted at Reda's explicit order: فرقة المسرح الحديث (1109379) and البيت الفني للمسرح (1113343), theatre companies, not makers. Recorded in _excluded.json; crawls skip them. No further deletions without his order.
- Counts now: 5538 makers. الإنتاج 289.
- Photo sheet 1-ph68.jpg: the 3 rate-limited Commons photos processed (1095649, 1100299, 2008602). photos.json now 2642 entries; new entries use the ["N-phKK.jpg", tile] string form.
- Wordmark: three header treatments (film-frame + letterspaced caps, bilingual Arabic/Latin lockup, maroon plate) were previewed locally for Reda; nothing published pending his choice.

## Update 2026-12-05 (00:10)
- Wordmark settled and published. Reda rejected two earlier rounds (three treatments, then eight options) as "no creativity". He picked option 1 (Bodoni Moda 700 SCREEN over letterspaced Italiana INDEX, maroon corner brackets, two short rules), then asked for it inside a light hollow film strip with the corner brackets dropped, then for the whole strip tilted -2.4 degrees with the lettering level inside (like the option 3 stamp).
- What is live now on all six pages (index, people, person, role, add, admin): an inline SVG, class "mk", viewBox "-9 -6 250 96", one group rotated -2.4 degrees holding the strip (thin maroon outline 1.2 + seven outlined perforations top and bottom) and the lettering group at translate(16,12). No fill, ivory/ink/maroon only. Header CSS per page: index 66px desktop / 58px mobile, the other pages 52px / 46px. The logo div keeps its original attributes (dir="ltr" on the inner pages is what keeps the mark on the left).
- Fonts: every page now loads Bodoni Moda 700 and Italiana from Google Fonts (added to the existing Playfair link, or to the Amiri/Plex link on role, add and admin). The mark breaks if that link is dropped.
- The old plain "Screen Index" text in the header is gone from all six files. Page <title> tags still say "Screen Index" for search, unchanged.
- Commits: one per file, each "… header: film-strip wordmark" (index: "Home header: …").
