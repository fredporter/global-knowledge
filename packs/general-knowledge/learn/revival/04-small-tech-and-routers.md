---
title: "Lesson 4 — Small tech and routers"
tags: [learn, revival, esp32, routers]
status: draft
spec: wiki_spec_obsidian.md
doctrine: udos-procedure
updated: 2026-12-01
personal: false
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

1. Confirm the chipset before promising anything — see the record. The router records'
   `spec` (legacy seed) claims name MediaTek MT7621/MT7628, Qualcomm Atheros QCA9558,
   Qualcomm IPQ8065 and Marvell Armada 385 parts; those are seed assertions, not captured
   facts. All five router records are `unverified` with evidence kind `spec` and
   `flash_eligible: false`, so no chipset here has earned a firmware promise.
2. A router with no qualified profile is **not** a flashing target. Lesson 4 stops at:
   re-purpose it as a **wired access point or mesh node on its stock firmware**, which
   needs no flashing at all.
3. Only when a profile is qualified do you move to firmware. The dataset will say
   `flash_eligible: true`; until then it says nothing and you do nothing.

## Exercise

Do the host-side half of this lesson honestly, in three parts. The board in the library is
`esp32-devkitc-v4`: rung `unverified`, evidence kind `spec` (a legacy Sonic seed datasheet —
"nobody has held the device"), `flash_eligible: false`, no support facts recorded.

1. **Capture read, no flash.** Open
   [[packs/sonic-engineering/tech/devices/esp32-devkitc-v4|tech/devices/esp32-devkitc-v4.md]] and say what
   capture from the host it is plugged into (Boards step 1) would change: it would replace
   a datasheet with an observation. Until that capture exists, `spec` can never rise above
   `unverified`, and nothing is flashed — the record's own procedure says "Do not flash
   this device."
2. **One-job program, drafted on the host.** Follow the physical-computing chapter this
   lesson cites, `~/Code/uCode/docs/manual/07-physical-computing-robotics.md` (uCode manual
   ch. 07: BBC BASIC serial verbs and a MODE 7 telemetry screen). Write — on paper, or in
   the `bbcbasic-console-darwin-arm64-6c302988` interpreter the software library pins
   `in-depot` — a first program with
   exactly one job (Boards step 4: a sensor that reports a number, an LED that shows
   state, a button that logs an event), structured like the chapter's examples: open the
   channel, read or send one value, print it, close. Do not use a vendor toolchain, and do
   not claim the board ran it: with `flash_eligible: false` and no captured profile, the
   program is a draft until a capture and a qualified profile exist.
3. **Router branch, no-flash only.** If your candidate is a router instead, pass only by
   stating the stock-firmware job: wired access point or mesh node on its stock firmware
   (Routers step 2), because every router record likewise carries `flash_eligible: false`.

**Pass if** you can read the record correctly — current rung `unverified`, evidence
`spec`, the four "Not yet known" gaps named — and you have drafted a one-job program
(not claimed as run on the board). The router branch passes only with the
stock-firmware AP/mesh statement and no flash instruction.

**Record:** [[packs/sonic-engineering/tech/devices/esp32-devkitc-v4|tech/devices/esp32-devkitc-v4.md]]
(dataset `datasets/device-capabilities.json`).

**Stop / not yet:** the ESP32 records rest on `legacy_claims`, which the record itself
calls "the seed author's assertions, not verified attributes". No vendor toolchain, no
flash, and no rung above `unverified` may be claimed from this exercise.

A drafted one-job program — or a stock-firmware router job stated without flashing —
read off a record that honestly stays at `unverified`. Nothing run, nothing flashed.

## What for

Because a spare router on the shelf is worthless and a spare router acting as a second
access point is infrastructure. The cheapest revival is the one that never needs a flash.
