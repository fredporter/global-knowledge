---
title: Contributor corpus rights audit — 2026-12-27
tags: [knowledge, harvest, submissions, rights]
personal: false
---

# Contributor corpus rights audit — 2026-12-27

Report-only audit of the 239 June Public contributor conversions held as
submissions pending rights review (see
[contributor-submission-manifest.md](contributor-submission-manifest.md)).
No corpus file was merged, moved, or deleted. Method: manifest plus
frontmatter and licence-signal scanning of the retired archive at
`~/Vaults/User/shared/retired/global-knowledge-june-public-20261225/contributor/`
on everland. Signal presence only — no excerpts reproduced. This is a
rights-signal triage, not legal advice; every "accept" still goes through
the reviewed Wizard submission path with attribution recorded.

## Inventory

- 239 files, 104.2 MiB total. By shelf: general 49, hunting 27,
  homestead 24, foraging 21, bushcraft 19, prepare 19, misc 16,
  defence 15, gardening 13, preserve 11, shelter 11, healing 7, rope 6,
  root README 1.
- Size: 5 files under 5 KB (stubs), 8 at 5–50 KB, 52 at 50–200 KB,
  109 at 200–500 KB, 47 at 500 KB–1 MB, 18 over 1 MB. The bulk are
  book-length conversions, as the manifest states.
- Frontmatter is uniform and provenance-free: all 239 carry
  `status: draft`, `created/updated: 2026-06-14`, title/tags/uid/topic —
  and **none carries an author, source, or licence field**. That gap is
  the systemic finding: rights cannot be established from metadata, only
  from signals inside each conversion.
- Licence signals in-file: "all rights reserved" in 184 files, ISBN in
  176, a copyright year in 168, publisher mention in 195,
  "no part of this book/publication" in 118. Only 6 files mention
  Creative Commons and 9 mention "public domain" — and on inspection
  most of those mentions are incidental (a chapter title, a cited
  source, a photo credit), not a licence for the work itself.
- Duplicates exist inside the held set (e.g. two normalised-identical
  title pairs, plus near-duplicate Bushcraft, Mini Farming Bible,
  Pocket Outdoor Survival Guide and Mountain Man Skills conversions).
  Dedupe before any future accept; never accept both copies.

## Classification

| Tranche | Count | Meaning |
|---|---|---|
| Clear signal — accept candidate | 3 | In-file rights statement supports reuse, pending Wizard review |
| Unclear — hold and verify | 27 | Plausible public-domain / government / institutional / old-work source, but the conversion itself does not establish rights |
| No rights — reject for canon | 209 | Commercial book conversions with no reuse licence; retain in retired archive only |

### Clear signal (3)

1. `contributor/README.md` — internal contributor documentation, not a
   third-party book. Acceptable as internal material (its links point at
   fork-only paths and would need repair).
2. `contributor/shelter/Camp life in the woods…` — Project Gutenberg
   edition; the file carries the Gutenberg public-domain statement.
   Accept with Gutenberg attribution/terms honoured.
3. `contributor/misc/HowtoOpt-OutoftheTechnocraticState2ndEd-FINAL.md` —
   carries a "reprinted under Creative Commons Attribution 4.0"
   statement. Accept only after confirming that statement covers the
   whole text, with CC BY attribution recorded in frontmatter.

### Unclear — hold and verify (27)

Do not merge these conversions. Verify the edition, or replace with a
clean public-domain/government source, then submit that.

- Government/military manuals (9) — underlying federal works are
  generally public domain, but several conversions are commercial
  reprints carrying "all rights reserved"/ISBN (added material may be
  copyrighted), and the Canadian manual is Crown copyright territory:
  U.S. Army Map Reading and Land Navigation Handbook; Map Reading and
  Land Navigation Army Study Guide; Special Operations Forces Medical
  Handbook; Canadian-Army-Survival-Manual-b-Gl-382-006-Fp-001;
  U.S. Army Combat Pistol Training Handbook; The Official U.S. Army
  Combat Skills Handbook; U.S. Army Guerrilla Warfare Handbook;
  The Official U.S. Army Illustrated Guide to Edible Wild Plants;
  The Complete U.S. Army Survival Guide to Shelter Skills, Tactics,
  and Techniques.
- Old works, verify original publication/edition (6): Deadfalls and
  snares (copyright 1907 in-file); Canoe and boat building (old manual,
  no date in-file); Shelters, Shacks and Shanties and Log Cabins: How
  to Build and Furnish Them (both conversions are 2011 reprints with
  "all rights reserved" — source a public-domain edition instead);
  Campcraft_RichardGraves; JARVIS-DC-Folk-Medicine-1960.
- Website/institutional, licence unstated or mixed (8): Dining on the
  Wilds (public-domain statement for information, CC for photos, yet
  also "all rights reserved" — mixed, needs owner confirmation);
  Hollowtop Outdoor Primitive School site capture; Ethnobotany-Field-
  Guide; AHEIA-Map-Compass; Teaching Organic Farming & Gardening
  (UCSC, 2002, ISBN — check institutional licence); Rural
  Electrification: Strategies for Distributed Generation; Solar
  Photovoltaic System Applications guidebook; A Bibliography of
  Cordage and Cordage Making.
- Tiny stubs, provenance unknown (4): A Soldier Must Be Able To Use A
  Map… 1983 (982 B); Basic wilderness survival skills (1,002 B);
  Traps_2004 (3,921 B); Lyric-Writing-Worksheet-Revised_copy (1,592 B).
  Too small to matter as corpus; verify origin or drop from the queue
  by decision, not by deletion here.

### No rights — reject for canon (209)

The remaining 209 are modern commercial book conversions (survival,
bushcraft, foraging, homestead, defence, prepper and general titles,
plus off-scope items such as business/marketing books in misc). 184
files in the full set state "all rights reserved"; absence of that
phrase in the rest reflects a dropped copyright page in conversion, not
a licence — several no-phrase files are plainly in-copyright commercial
titles. Recommendation: reject all 209 as canon submissions. Keep them
only in the retired archive as a bibliography/topic-lead list: titles
may inform original shelf writing and reading lists, but text must not
be merged, quoted at length, or published. The repo's MIT LICENSE
cannot cover them, and merging any would contaminate the canonical
mirror's licence posture.

## Recommendations, in order

1. Accept tranche (3): submit Camp Life (Gutenberg) and, after scope
   confirmation, How to Opt-Out (CC BY 4.0) through Wizard review with
   author/source/licence frontmatter added. Treat the contributor
   README as internal docs, not corpus.
2. Hold tranche (27): one verification pass per file — confirm edition
   and rights holder, prefer replacing government/old-work conversions
   with clean public-domain sources, and record the evidence in the
   submission. Expect roughly the 9 government manuals and 2–4 old
   works to become acceptable in replaced form; website/institutional
   items need an explicit licence or owner permission.
3. Reject tranche (209): mark rejected-for-canon in the manifest
   workflow so they stop being re-audited; retain the retired archive
   unchanged (no deletes in this audit). Use titles only as leads for
   original writing.
4. Fix the pipeline: require `author`, `source`, and `licence`
   frontmatter on every future contributor submission, and reject at
   intake any book-length conversion without them. The 2026-06-14 batch
   shows what happens otherwise: 239 files, zero provenance fields.
5. Dedupe the held set before any accept so duplicate conversions of
   the same book are never both submitted.

Counts: 239 audited = 3 clear + 27 hold-verify + 209 reject-for-canon.
