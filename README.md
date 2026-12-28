---
title: Global Knowledge
tags: [knowledge, readme]
personal: false
---
# Global Knowledge

Maintainer source for uDOS reference editions, standards and datasets. The installed baseline belongs in `~/Public/global-knowledge`; Shared and Vault overlays preserve personal changes separately. Canon curation belongs to the external Wizard/maintainer workflow.

This branch is a selective reconciliation proposal based on upstream, not a complete knowledge edition. Historical corpus and assets remain in `recovery/consolidation-2026-11-10`; neither their distribution rights nor their release readiness are established here. No installed baseline is changed by checking out this repository.

- [Edition plan](docs/developer-notes/EDITION_PLAN.md)
- [Enhancement planning notes](research/enhancement-plan.md)
- [Layering and contribution contract](docs/specs/KNOWLEDGE_LAYERING_AND_CONTRIBUTION_SPEC.md)
- [Container semantics and capacity planning](standards/CONTAINER-STANDARDS.md)
- [USX surface style and recipes](standards/USX-STYLE-SPEC.md)
- [GridCore lattice and recipe display profiles](standards/GRIDCORE-LATTICE-SPEC.md)
- [Host reference contract](datasets/SOVEREIGN_HOST_REFERENCE.md)
- [Seed research pilot](research/length-conversions.md)
- [Navigation curation proposal](research/navigation.md)

Published documents must pass the privacy and feed gate in the [layering and contribution contract](docs/specs/KNOWLEDGE_LAYERING_AND_CONTRIBUTION_SPEC.md): every document declares `personal: false`, enforced by `python3 bin/check_privacy.py`. Retained VERSION is upstream prerelease metadata, not proof of a verified edition. Standards and datasets beyond this proposal require selective review before import. Runtime code, environments and services remain with product owners.

## Shelves

- [General](general/README.md)
- [Places](places/README.md)
- [Teletext](teletext/README.md)
- [Communication](communication/README.md)
- [Datasets](datasets/README.md)
- [Elements](elements/README.md)
- [Environment](environment/README.md)
- [Fire](fire/README.md)
- [Food](food/README.md)
- [Learn](learn/README.md)
- [Making](making/README.md)
- [Medical](medical/README.md)
- [Navigation](navigation/README.md)
- [Reference](reference/README.md)
- [Research](research/README.md)
- [Shelter](shelter/README.md)
- [Skills](skills/README.md)
- [Standards](standards/README.md)
- [Survival](survival/README.md)
- [Tech](tech/README.md)
- [Water](water/README.md)
- [Wellbeing](wellbeing/README.md)

## Library

- [Link plan 2026-12-24](research/link-plan-2026-12-24.md)
- [Universal wiki link and tag standard](standards/WIKI-LINK-TAG-STANDARD.md)
- [Feed](feed.md)
- [Changelog](CHANGELOG.md)

## Vision (2026-12-28)

global-knowledge is the canonical published knowledge library: one Wizard-owned wiki, updated by Submission, read-only with uCode, offline-first.

Part of the Swiss-army library: Skills, Snacks and markdown (memory) that
users arrange their way; break-off modules that just work standalone,
including cut-down installs on older machines; offline-first with the
user and home network at the centre; Sonic Screwdriver for Terminal
ops, CmMint for Desktop, Macs first-class; Depot-pinned third-party
software so outsourced pieces are no maintenance; rid proprietary where
a lean open replacement does the job. Canonical statement:
`~/Code/MarkSmith/docs/VISION.md` (github.com/fredporter/MarkSmith,
`docs/VISION.md`). Developer notes live in `docs/developer-notes/`,
separated from general docs and specs — see the docs index.
