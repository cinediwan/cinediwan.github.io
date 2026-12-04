# Screen Index - internal handoff (not part of the site)

Updated: 4 Dec 2026, 12:57 EET

## Live state
- 3,683 people, 102,987 credits. Rule: a person needs at least 5 works to be listed (Reda, 4 Dec 2026).
  3,902 people with fewer were removed from the index parts, _meta.json and shards.
- Site: index.html = home (hero, 8 section cards with featured names). people.html = directory
  (?fam=<dir|cam|edt|snd|art|wrt|prd|arc>, ?q=). person.html = person page. role.html, add.html, admin.html.
- Index split into 10 parts (index.json..index10.json) listed in indexparts.json. Shards: data1..data79
  (listed in shards.json; some now hold fewer people). Entry field "s" = shard file.
- _meta.json: {v:2,f:["id","nat"],people:[[id,nat],...]}, 3,683 rows.
- Sections: الإخراج 799, التصوير 398, المونتاج 274, الصوت والموسيقى 373, الفنون 512, الكتابة 46,
  الإنتاج 25, أرشيف الرواد 1,256.

## Rules (from Reda)
- Egyptian works are the criterion, not nationality. No actors, no companies, no theatre except his own page.
- Titles, years, types, roles from elCinema only. Photos only free-licensed with credit.
- Archive (أرشيف الرواد): last credit before 2000 or a death date in data (field dy). Featured archive
  entries use field af (1 = first). Featured people (field featured) have no recorded death and last credit 2000+.
- Active = last credit 2020+, internal only, no badge. No deceased markers. Credits after 2026 show (قادم).
- Never merge or delete role titles. Reda's page (reda-ezawy) is not edited.
- Single-file cap 262,145 bytes. Deploy through the GitHub web editor only.

- No visible label, badge, star, heading or explanatory text about "featured" (مميز) anywhere on the site (Reda, 4 Dec 12:51).
  The featured order itself stays (featured people first in section pages and on home cards), unlabeled.
  No text addressed to the assistant in any site page.

## Growth
- Source: elCinema index and filmography pages, crawled politely. New people need 5+ works to be added.
- Unpublished small departments and the production and writing departments still have missing people.

## Deploy notes
- The 4 Dec swap is complete: index.html is the new home, people.html the directory, and the old
  directory page was replaced. Preview files index-new.html and people-new.html are leftovers (can be deleted).
- Commits trigger a Pages build each. Group edits in few commits when possible.
- Files 1-index-style-a/b/c.html were uploaded by someone else (not by the deploy); they are not linked from the site.

## Pending (not done)
- Research list: non-Egyptian crew who have Egyptian works (name, section, count of Egyptian works, source). Research only, no records without Reda's review.
- Growth: small departments (about 1,000 people), production and writing departments. Only people with 5+ works are added.
- Cleanup: delete the unused preview files index-new.html and people-new.html (optional).
- Wikidata-based death checks for archive and featured people when new data arrives.
- Deploy: GitHub web editor, one commit per file; group edits to avoid many Pages builds.
