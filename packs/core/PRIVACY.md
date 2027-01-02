---
title: Privacy gate
tags: [knowledge, packs, privacy]
personal: false
---
# Privacy gate

Layer 0 canon is public by construction. The gate is deny-by-default: a document may ship only when its frontmatter declares `personal: false`. A missing flag is denied. A `personal: true` document stays in Vault or Shared overlays.

The collection checker is `python3 bin/check_privacy.py`. Run it on one copied module with `python3 bin/check_privacy.py --root <module-folder>`.

The same scan rejects person/tag/topic placeholders, unresolved templating markers, absolute host paths, email addresses (except the documented `you@example.com` placeholder) and credential-shaped strings. See the [layering and contribution contract](specs/KNOWLEDGE_LAYERING_AND_CONTRIBUTION_SPEC.md).
