---
title: "Lesson 3 — Build offline media"
tags: [learn, revival, depot, ventoy]
status: draft
spec: wiki_spec_obsidian.md
doctrine: udos-procedure
updated: 2026-12-01
---

# Lesson 3 — Build offline media

**Time:** 60 minutes. **You need:** an 8 GB USB stick and the Depot.

## Objective

Produce installation media that works with no network at all, and prove it before
touching the candidate. If the internet is required, the rescue is not a rescue.

## Steps

1. Prove the Depot can restore its artifacts without a network:
   `cd ~/Code/uCore && python3 scripts/depot_drill.py`
2. Confirm the media artifacts are pinned and present:
   `./scripts/depot_coverage.py` — look for `ventoy-1.1.18-linux`, `mint-cinnamon-iso`
   and `mint-xfce-iso`.
3. Write the Ventoy tool to the stick, then copy the ISO onto it unmodified. Ventoy boots
   the image as a file; you are not extracting anything, which is why one stick can carry
   several editions.
4. Apply the Sonic skin from `sonic-ventoy-skin-1.1.18` if you want the boot menu to look
   like the rest of the ecosystem. Cosmetic, but it makes the media identifiable at a
   glance in a box of sticks.
5. Boot the candidate **from USB only**. Do not install yet. Confirm the desktop loads,
   the network works, and the disk you are about to touch is the disk you think it is.

## What to notice

- `mint-xfce-iso` is the light edition: choose it for machines with 4 GB or less.
  `mint-cinnamon-iso` wants more room to breathe.
- Every one of these artifacts is hash-verified in the drill. A stick that installs from
  an unverified image is a guess wearing a progress bar.
- Nothing in this lesson writes to the candidate's disk. Booting is not installing.

## Evidence of completion

A stick that boots the candidate into a working desktop with the network cable unplugged.

## What for

Because the machine you are reviving is often the machine you would have used to look up
how to revive it. Offline media is what breaks that dependency, and it is the same reason
the Depot exists at all.
