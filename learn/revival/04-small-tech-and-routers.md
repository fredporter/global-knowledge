---
title: "Lesson 4 — Small tech and routers"
tags: [learn, revival, esp32, routers]
status: draft
spec: wiki_spec_obsidian.md
doctrine: udos-procedure
updated: 2026-12-01
---

# Lesson 4 — Small tech and routers

**Time:** 60 minutes. **You need:** one board or router from the library.

## Objective

Give a board or a router one job it can do forever. Small tech is the cheapest revival
there is: a router that becomes a mesh node costs nothing and saves a machine.

## Boards (ESP32 family)

1. Capture from the host it is plugged into — the board has no probes of its own:
   `python3 scripts/device_capture.py --lane personal`
2. Check the record's rung and gaps in `tech/devices/<record>.md`.
3. Write a first program in **uCode**, not in a vendor toolchain: the boards in the
   library are there because uCode can drive them. Start with
   `~/Code/uCode/docs/manual/07-physical-computing-robotics.md`.
4. Give it one job: a sensor that reports a number, an LED that shows state, a button
   that logs an event. One job, done, is the whole lesson.

## Routers

1. Confirm the chipset before promising anything — see the record:
   MediaTek MT7621/MT7628, Qualcomm Atheros, Qualcomm IPQ, Marvell Armada all behave
   differently, and only some accept open firmware without a fight.
2. A router with no qualified profile is **not** a flashing target. Lesson 4 stops at:
   re-purpose it as a **wired access point or mesh node on its stock firmware**, which
   needs no flashing at all.
3. Only when a profile is qualified do you move to firmware. The dataset will say
   `flash_eligible: true`; until then it says nothing and you do nothing.

## Evidence of completion

One device doing one job, and a record that says what it is being used for.

## What for

Because a spare router on the shelf is worthless and a spare router acting as a second
access point is infrastructure. The cheapest revival is the one that never needs a flash.
