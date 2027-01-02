---
uid: global-knowledge-enhancement-plan
title: Global Knowledge enhancement plan
tags: [planning, curation, evidence]
personal: false
---

# Global Knowledge enhancement plan

Status: planning note for Wizard review. Baseline: source revision `5ce15f6`.
Use this note to propose changes to the public Layer 0 corpus. Keep restricted
research in its originating vault and bring forward only material approved for
public review. The Git history of this note records proposal changes and
decisions. Released editions select content through their manifests.

## Proposed work

| Priority | Area | Enhancement | Acceptance |
| --- | --- | --- | --- |
| 1 | Core edition | Start with the two existing navigation articles and the four exact length conversion fields. Record the reviewed candidate paths and separate content, evidence and release decisions. | Verify the evidence and rights for the selected files. Check that uCore and Teletext can open the same articles offline and that the dataset fields retain their existing keys and units. |
| 2 | Standards | Inventory consumers of the deferred GridCore and USX JSON changes before reconsidering removals. Review Prose and display links against the standards already present in canon. | Record each proposed key change and an owning consumer check. Preserve stable identifiers or include a tested migration. |
| 3 | Seed datasets and catalogues | Record owner, source locator, units, precision and update basis for each reviewed field in world parameters. Inventory the existing Sonic device catalogue source and schema before proposing a canonical update. | Verify representative values and catalogue keys against primary evidence. Check consumers for schema compatibility. Keep calculations in the consuming products. |
| 4 | Discovery and local footprint | Check topic entry points, stable UIDs, relative links and index coverage. Define edition manifests that select from one corpus and keep maintainer planning notes outside the installable reader selection. | Rebuild the index deterministically. Open selected articles and citations offline in the target readers. Record installed bytes by edition and verify that readers can reuse the same content. |
| 5 | Contribution and release | Prepare a small review packet with the source revision, diff, evidence, reuse basis and affected consumers. Keep acceptance of a canon patch and installation of an edition as separate decisions. | Wizard sign-off records the accepted commit. A disposable install verifies the manifest, overlay precedence and rollback before release. |

## Research and writing notes

Use one bounded topic per planning note. Record the question, the starting Git
revision, paths or dataset keys in scope, proposed change, and unresolved
questions. Pin evidence to the claim or field it supports. Record the source
URL, section or table, access date, and reuse basis, and record the hash of
the reviewed file or evidence capture where available.

Research can propose source candidates. Enhance and writing tools can draft
Markdown edits from approved excerpts and return a diff for review. Preserve
existing UIDs, citations and dataset keys through the edit. The Wizard checks
claims and rights against the evidence, then links the decision to the
accepted commit. Record open questions alongside the corresponding proposal.

## Existing decisions and evidence

- [[docs/developer-notes/EDITION_PLAN|Offline edition plan]]
- [[packs/core/specs/KNOWLEDGE_LAYERING_AND_CONTRIBUTION_SPEC|Layering and contribution contract]]
- [Core edition candidate scope](core-scope.md)
- [Navigation curation proposal](navigation.md)
- [Exact length conversion research](length-conversions.md)
- [[docs/developer-notes/CURATION-2026-11-27|Tranche 2 curation and deferred standards]]
- [[packs/ucode-teletext/standards/PROSE-STANDARDS|Prose standards]]
- [[packs/sonic-engineering/datasets/world_parameters.json|World parameters]]
- [[packs/sonic-engineering/datasets/distribution_catalogue.json|Distribution catalogue]]
