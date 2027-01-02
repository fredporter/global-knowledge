---
title: Knowledge pack module contract
tags: [knowledge, packs, contract]
personal: false
---
# Knowledge pack module contract

This folder is an independent markdown module. Copy it, zip it, put it on USB, publish it, or split it to its own repository. It does not need the other packs, and it does not need a runtime.

## Rules

- Markdown is canonical. Read it in MarkSmith, Macro, Obsidian, or as plain files.
- Every document declares `personal: false`. A missing flag is denied.
- Links inside this module are relative paths. They must resolve with this folder as the root.
- Links to other packs are optional wiki references (`[[uid|Label]]` or `[[packs/<slug>/...|Label]]`). If the other pack is absent, the label stays readable and nothing else breaks.
- Identity is the document UID when one exists. Paths may move; the UID does not.
- This contract page is copied into every pack. It is not a runtime dependency on Core.
- Generated files (`pack.json`, `_index.json`) are written by `python3 bin/build_packs.py` in the collection repository. A copied module remains readable if those files are stale; regenerate them in the collection.

## What this module does not contain

Contributor corpus held or rejected for rights stays out. Personal Vault and Shared overlays stay out. Secrets stay out.
