---
title: "Lesson 1 — Choose what to revive"
tags: [learn, revival, devices]
status: draft
spec: wiki_spec_obsidian.md
doctrine: udos-procedure
updated: 2026-12-01
personal: false
---

# Lesson 1 — Choose what to revive

**Time:** 30 minutes. **You need:** a pile of candidates and a notebook.

## Objective

Pick two machines to work on, and be able to say why each one earned its place. The
hardest part of revival is not the flashing; it is refusing to spend a weekend on a
machine that cannot do the job you have in mind.

## Steps

1. List every candidate with three facts you can see without opening it: what it is, what
   it has (RAM, storage, ports), and what state it is in.
2. For each one, write the job you would give it. "A backup server" is a job. "Something
   with Linux" is not.
3. Check the device library for a record:
   `~/Code/global-knowledge/tech/devices/device-capabilities.md`.
   A model in the library has a procedure; a model that is not needs Lesson 2 first.
4. Rank by **job fit, not by nostalgia.** A 2010 laptop with 2 GB of RAM running uCore
   surfaces as a kitchen terminal is a better revival than a workstation that needs a
   new power supply to prove a point.
5. Write your two picks and their jobs into `~/Documents/Vault` — that is the personal
   lane, and ownership belongs there.

## Exercise

Turn your shortlist into variables, following Practice Exercise 1 (Personal Info) in
[[udos-guide-tech-20260129131800-UTC-L300AB82|tech/variables.md]] — uCode manual §4, Variables. Store each
candidate as a name, a RAM figure, a job, and a rung, then print the shortlist:

```ucode
SET pick1 = "macbook-air"
SET pick1_ram_gb = 24
SET pick1_job = "name the job, not the machine"
SET pick1_rung = "verified"

SET pick2 = "dell-2020-pc"
SET pick2_ram_gb = "not recorded"
SET pick2_job = "name the job, not the machine"
SET pick2_rung = "unverified"

PRINT "$pick1: $pick1_ram_gb GB, rung $pick1_rung, job: $pick1_job"
PRINT "$pick2: $pick2_ram_gb GB, rung $pick2_rung, job: $pick2_job"
```

Replace each job with the real job from Step 2 above, and read every rung and RAM figure
off the record it names. Quote the level verbatim, then read the caveat before you
believe it: `macbook-air` carries level `verified` with evidence kind `verified` (Apple
M2, 24 GB), while `dell-2020-pc` is `unverified` with evidence kind `declared` and no
support facts recorded — so its RAM variable must say "not recorded", never a guessed
number. Then check the trap: `imac-m2` must not appear as a USB/Linux pick, because its
record says "Apple Silicon: uDos runs natively, no Linux install is wanted or needed".

**Pass if** each pick names a job (not "something with Linux"), each quoted level and
evidence kind matches its record verbatim, `macbook-air`'s "observed once" caveat is
stated alongside its `verified` level, and the iMac is not picked as a USB/Linux target.

**Record:** [[packs/sonic-engineering/tech/devices/macbook-air|tech/devices/macbook-air.md]] and
[[packs/sonic-engineering/tech/devices/dell-2020-pc|tech/devices/dell-2020-pc.md]] (dataset
`datasets/device-capabilities.json`); contrast `imac-m2` in the same library.

**Stop / not yet:** quote `macbook-air`'s level and evidence kind separately — the record
says `verified` yet carries the caveat "observed once; verified needs a reproduced profile
on this class", and its `flash_eligible` is `false` with `boot_from_usb` and
`ventoy_compatible` still `null`. A shortlist earns a place in Lesson 2, not a boot.

Two named machines, each with a named job and a stated reason. Written down like that,
it is a shortlist — evidence of your choices, kept in your personal log, not a dataset
declaration.

## What for

Because a revival with no purpose produces a machine that boots once and is never used
again. The purpose decides the operating system, the media and the rung you need to
reach — and it is the only part of this pathway that requires judgement rather than a
command.
