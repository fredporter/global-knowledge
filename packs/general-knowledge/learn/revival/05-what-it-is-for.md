---
title: "Lesson 5 — What it is for"
tags: [learn, revival, ucore]
status: draft
spec: wiki_spec_obsidian.md
doctrine: udos-procedure
updated: 2026-12-01
personal: false
---

# Lesson 5 — What it is for

**Time:** 45 minutes. **You need:** a machine or client device with a named job — the
exercise below uses the client-only `ipad` record, because no boot is earned yet.

## Objective

Turn a booting machine into a used one. This is the lesson that decides whether the
revival worked, and it is the one people skip.

## Three jobs that suit revived hardware

| Job | What it needs | Why revived hardware is good at it |
| --- | --- | --- |
| **Surface client** | a browser, a screen, a network | a revived laptop or tablet is a display for uCore; nothing else is installed |
| **Quiet server** | low power, always on, a disk | the machine has already been paid for and its failure is not a disaster |
| **Study station** | uCode, a keyboard, a lesson | slow hardware teaches economy, and BBC BASIC runs on almost nothing |

## Steps

1. Open a surface on the revived machine: start uCore on the host, then browse to it.
   Remember the boundary — the API refuses non-loopback requests unless the host sets
   `UCORE_ALLOW_REMOTE=1`. Set it deliberately or use the host's own screen.
2. Write the job into the record's caveats so the next person knows what the machine is
   for. A device with a purpose gets maintained; an anonymous one gets recycled again.
3. If the job depends on the machine staying up, note that the monitor and the display
   are the parts most likely to fail first. Design for a headless reboot.
4. Optional: write a small uCode program that gives the machine a visible heartbeat — a
   clock, a status board in MODE 7 — so a dead machine looks dead.

## Exercise

Prove the job with a three-use log, following the worked program in
[[udos-guide-tech-20260130173000-UTC-L300AB22|tech/ucode-mini-game.md]] — uCode manual §6/§7 (variables, a
`WHILE` loop, a conditional). Turn the loop into a use counter: keep a `uses` variable,
increment it each time the machine does its job, and print "Too low" while the count is
under three — exactly the shape of the mini-game's guess loop, with logging instead of
guessing:

```ucode
SET uses = 0

WHILE $uses < 3
    SET uses = $uses + 1
    PRINT "Use $uses of 3: date, job done, in the ~/Documents/Vault log"
    IF $uses < 3 THEN
        [ASSISTANT|ASK*Too low — log another use]
    ELSE
        [ASSISTANT|ASK*Passed: the machine has a job]
    END
END
```

1. Pick the named job from the table above for
   [[packs/sonic-engineering/tech/devices/ipad|tech/devices/ipad.md]]: its record is rung `unverified`,
   evidence `declared`, profile fit `browser-client`, client-only — it hosts uCore surfaces
   in a browser and does not run uDos.
2. Log three real uses (date + job done) in the **personal lane**, `~/Documents/Vault` —
   not in canon, and not written into the dataset record's caveats (that is a Wizard-owned
   dataset edit, not part of this exercise).
3. State the loopback boundary correctly, in the record's own wording: the uCore API binds
   to `127.0.0.1` and refuses non-loopback requests unless `UCORE_ALLOW_REMOTE=1` is set on
   the host; a tablet browser reaches it at `http://<host>:8484` only because the host set
   that variable deliberately. Setting it is a decision, never a fix to copy blindly.

Optional, as in Step 4 above: sketch the MODE 7 heartbeat (clock or status board) the
machine would show — modelled on the mini-game's print-and-ask shape — but the log, not
the sketch, is what passes this exercise.

**Pass if** three dated uses are logged in `~/Documents/Vault` (the personal lane, not
canon), and the `UCORE_ALLOW_REMOTE=1` / loopback boundary is stated correctly.

**Record:** [[packs/sonic-engineering/tech/devices/ipad|tech/devices/ipad.md]] (dataset
`datasets/device-capabilities.json`).

**Stop / not yet:** `ipad` is `unverified` / `declared` with `flash_eligible: false`:
client-only means nothing is installed on it, and using it three times earns a purpose —
not a rung.

Three dated uses in your personal log, and the loopback boundary stated. The log — not
the dataset record — carries the job: the `ipad` record stays `unverified` / `declared`.

## What for

Because "it boots" is a test result, not an outcome. The pathway exists to produce
machines that are working, not machines that are merely alive — and a revival that ends
at the login screen has only moved the problem.
