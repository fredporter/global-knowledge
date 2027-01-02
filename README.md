---
title: Global Knowledge
tags: [knowledge, readme]
personal: false
---
# Global Knowledge

Maintainer source for uDOS reference editions, standards and datasets. The installed baseline belongs in `~/Public/global-knowledge`; Shared and Vault overlays preserve personal changes separately. Canon curation belongs to the external Wizard/maintainer workflow.

This repository is the module collection and catalogue generator. Each knowledge pack under `packs/` is an independent markdown module: copy one folder and it stays readable.

This branch is a selective reconciliation proposal based on upstream, not a complete knowledge edition. Historical corpus and assets remain in `recovery/consolidation-2026-11-10`; neither their distribution rights nor their release readiness are established here. No installed baseline is changed by checking out this repository.

- [Edition plan](docs/developer-notes/EDITION_PLAN.md)
- [Enhancement planning notes](packs/general-knowledge/research/enhancement-plan.md)
- [Layering and contribution contract](packs/core/specs/KNOWLEDGE_LAYERING_AND_CONTRIBUTION_SPEC.md)
- [Container semantics and capacity planning](packs/sonic-engineering/standards/CONTAINER-STANDARDS.md)
- [USX surface style and recipes](packs/ucode-teletext/standards/USX-STYLE-SPEC.md)
- [GridCore lattice and recipe display profiles](packs/ucode-teletext/standards/GRIDCORE-LATTICE-SPEC.md)
- [Host reference contract](packs/sonic-engineering/datasets/SOVEREIGN_HOST_REFERENCE.md)
- [Seed research pilot](packs/general-knowledge/research/length-conversions.md)
- [Navigation curation proposal](packs/general-knowledge/research/navigation.md)

Published documents must pass the privacy and feed gate in the [layering and contribution contract](packs/core/specs/KNOWLEDGE_LAYERING_AND_CONTRIBUTION_SPEC.md): every document declares `personal: false`, enforced by `python3 bin/check_privacy.py`. Each pack also has its own gate: `python3 bin/check_privacy.py --root packs/<slug>`. Retained VERSION is upstream prerelease metadata, not proof of a verified edition. Standards and datasets beyond this proposal require selective review before import. Runtime code, environments and services remain with product owners.

## Packs

- [Core](packs/core/README.md)
- [Survival & Offline](packs/survival-offline/README.md)
- [Food & Cooking](packs/food-cooking/README.md)
- [Making & Home](packs/making-home/README.md)
- [General Knowledge](packs/general-knowledge/README.md)
- [Science / Elements](packs/science-elements/README.md)
- [uCode & Teletext](packs/ucode-teletext/README.md)
- [Sonic / Engineering](packs/sonic-engineering/README.md)

Generated catalogue: [catalogue.json](catalogue.json). Pack hashes and indexes: `python3 bin/build_packs.py`. Independence proof: `python3 bin/check_module_independence.py`.

## Library

- [Link plan 2026-12-24](packs/general-knowledge/research/link-plan-2026-12-24.md)
- [Universal wiki link and tag standard](packs/core/standards/WIKI-LINK-TAG-STANDARD.md)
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
