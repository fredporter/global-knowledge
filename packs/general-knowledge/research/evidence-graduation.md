---
title: Evidence graduation audit — 2026-12-25
tags: [knowledge, research, evidence, provenance]
personal: false
---
# Evidence graduation audit — 2026-12-25

Every evidence manifest in this shelf, checked against the corpus
as committed on 2026-12-25. Graduation here means the evidence is
current and the cited file is live in its shelf; it does not grant
edition approval, which stays with Fred and the Wizard review
named in [Core edition candidate scope](core-scope.md).

Verify any time from this repo alone:

```sh
python3 bin/check_evidence.py
```

That checker replaces the sibling-checkout audit script the older
research notes pointed at, which no longer exists on the hosts.
It proves each manifest's sha256 pins, exact JSON values, titles,
UIDs and sibling links, and that every check still names its
source, locator, access date and reuse basis.

## Result: 3 manifests, 4 files, 10 checks

| Manifest | Cites | State |
| --- | --- | --- |
| `core-length-conversions.evidence.json` | [[packs/sonic-engineering/datasets/length_conversions.json|Length conversions]] | Graduated: hash matches, all 4 exact values verified against NIST Handbook 44 |
| `length-conversions.evidence.json` | [[packs/sonic-engineering/datasets/world_parameters.json|World parameters]] | Graduated: hash matches, all 4 exact values verified; see the [Length conversion seed audit](length-conversions.md) and [World parameters audit](world-parameters.md) |
| `navigation.evidence.json` | [[udos-guide-navigation-20251204193500-UTC-L300AB73|Map Reading]], [[udos-guide-navigation-20251204193000-UTC-L300AB68|Compass Use]] | Evidence current, edition pending: hashes refreshed 2026-12-25 (below); candidate still awaits Wizard approval per [Core edition candidate scope](core-scope.md) |

## The navigation hash refresh

Both navigation hashes were stale. The cause was traced, not
assumed: commit `61face1` (privacy gate, `personal: false`
corpus-wide) added exactly one frontmatter line to each file, and
the pre-change file hashes match the old manifest byte for byte.
Titles, UIDs and the sibling links between the two articles are
unchanged, and no body text moved. The manifest now pins the
current files. A future hash change without that kind of proof is
a new diff review, not a refresh.

## What remains open

- Edition approval for the core candidate (navigation pair plus
  length dataset) is a decision, not an evidence gap.
- New evidence joins this shelf with a manifest the checker can
  verify, or it does not graduate.
- Licence-restricted catalogue rows are a separate register:
  [[packs/sonic-engineering/datasets/provenance|Dataset provenance]] describes each
  one and what would clear it.

## Related

- [Research](README.md)
- [[packs/sonic-engineering/datasets/provenance|Dataset provenance]]
- [Link plan — 2026-12-24](link-plan-2026-12-24.md)
- [[docs/developer-notes/EDITION_PLAN|Edition plan]]
