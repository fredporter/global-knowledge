---
title: "Lesson 5 — What it is for"
tags: [learn, revival, ucore]
status: draft
spec: wiki_spec_obsidian.md
doctrine: udos-procedure
updated: 2026-12-01
---

# Lesson 5 — What it is for

**Time:** 45 minutes. **You need:** a machine that now boots.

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

## Evidence of completion

The machine has been used for its job three times, and the record says what the job is.

## What for

Because "it boots" is a test result, not an outcome. The pathway exists to produce
machines that are working, not machines that are merely alive — and a revival that ends
at the login screen has only moved the problem.
