---
title: Repurpose old tech — the revival pathway
tags: [learn, pathway, revival, devices]
status: draft
spec: wiki_spec_obsidian.md
doctrine: udos-procedure
updated: 2026-12-01
personal: false
---

# Repurpose old tech

A pathway for taking hardware that someone has finished with and giving it a second job,
without destroying what is on it and without pretending to know things about it that
nobody has checked.

It is built on two habits the rest of the ecosystem already enforces: **capture before
you act**, and **never claim more than you have observed**. A machine that has been
photographed, probed and written down is worth more than one that has been flashed
hopefully.

## Lessons

| # | Lesson | You end up with | Exercise (pass in ≤8 words) |
| --- | --- | --- | --- |
| 1 | [Choose what to revive](01-choose-what-to-revive.md) | a shortlist with reasons, not a pile of junk | two picks, jobs and rungs verbatim |
| 2 | [Capture and identify](02-capture-and-identify.md) | the four gaps named, rung unchanged | guard stops at `unverified`/`declared` |
| 3 | [Build offline media](03-build-offline-media.md) | artifacts found in-depot, boot still gated | stop gate respected, artifacts in-depot |
| 4 | [Small tech and routers](04-small-tech-and-routers.md) | a one-job draft, or a stock-firmware job | capture read, one-job draft, never flashed |
| 5 | [What it is for](05-what-it-is-for.md) | three dated uses in your personal log | three dated uses logged, loopback stated |

## What this pathway refuses to do

- It will not tell you to flash a device that has no qualified profile. `sonic` reports
  what it knows; the dataset records the rung; the lesson waits.
- It will not assume a machine is disposable because it is old. uDos is a universal layer
  that preserves the host, and a revival that loses someone's photos is not a revival.
- It will not teach a third-party stack. uCode is the tech stack here, BBC BASIC is the
  language, and the programs you write in these lessons run in uCode.

## The devices this pathway starts from

Whatever is in the device library: see
[[packs/sonic-engineering/tech/devices/device-capabilities|device capabilities]]. The dataset currently records
21 devices — 1 laptop, 2 desktops, 6 ESP32 boards, 5 routers, 3 tablets and 4 platform
records. One of them (`macbook-air`) carries rung `verified`; the other 20 are
`unverified`, none is at `observed` or `qualified`, and none is `flash_eligible`.
Anything else needs a record before it needs a lesson.
