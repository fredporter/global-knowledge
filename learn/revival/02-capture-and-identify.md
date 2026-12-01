---
title: "Lesson 2 — Capture and identify"
tags: [learn, revival, devices, capture]
status: draft
spec: wiki_spec_obsidian.md
doctrine: udos-procedure
updated: 2026-12-01
---

# Lesson 2 — Capture and identify

**Time:** 45 minutes. **You need:** the candidate powered on and one working host.

## Objective

Turn a machine from something you *think* you know into something the record says is
`observed`. This is the lesson that teaches the whole ecosystem's habit: evidence before
claims.

## Steps

1. Run a read-only capture. Nothing here writes to the candidate; it only reads what the
   machine reports about itself.
   `cd ~/Code/uCore && python3 scripts/device_capture.py --lane personal --timeout 60`
2. Read what it found **without** changing canon:
   `python3 scripts/device_observe.py --dry-run`
3. Apply it. If the model is new to the dataset, add `--create`:
   `python3 scripts/device_observe.py`
4. Confirm the rung moved, and read the honest gaps that remain:
   `python3 -c "import sys;sys.path.insert(0,'backend');from app.services import device_research;print(device_research.report(record='<record-id>'))"`
5. Open the generated procedure the dataset produced for that record and follow it.

## What to notice

- The serial and hardware UUID went to `~/Vault`, not to canon. Canon describes models;
  a serial describes one machine. That is why the capture redacts before it writes.
- A `spec`-sourced record can never rise above `unverified`. Only a capture moves it, and
  the evidence field names the capture bundle that did it.
- `observed` is not `verified`. Observed means *seen once on real hardware*. Verified
  means *reproduced offline on a qualified profile*. The lessons stop at observed until
  Lesson 3 proves the restore.

## Evidence of completion

A record at rung `observed`, with `evidence.kind: observed` naming a capture bundle, and
a support matrix containing facts you did not type yourself.

## What for

Because every later instruction — which ISO, which profile, whether it can boot from USB
at all — depends on knowing what the machine actually is. Guessing here costs hours
later, and sometimes costs someone's data.
