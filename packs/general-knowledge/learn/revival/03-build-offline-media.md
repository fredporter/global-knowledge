---
title: "Lesson 3 — Build offline media"
tags: [learn, revival, depot, ventoy]
status: draft
spec: wiki_spec_obsidian.md
doctrine: udos-procedure
updated: 2026-12-01
personal: false
---

# Lesson 3 — Build offline media

**Time:** 60 minutes. **You need:** an 8 GB USB stick and the Depot.

## Objective

Produce installation media that works with no network at all, and prove it before
touching the candidate — and stop before booting or installing if the record has not
earned it (today's records say `boot_from_usb: null`). If the internet is required, the
rescue is not a rescue.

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
5. Boot the candidate **from USB only — and only if its record says `boot_from_usb` is
   not `null`**. Do not install yet. Confirm the desktop loads, the network works, and
   the disk you are about to touch is the disk you think it is. If the record says
   `null` (every record in the library does today), this step waits: building the stick
   is earned, booting it is not.

## What to notice

- `mint-xfce-iso` is the light edition: choose it for machines with 4 GB or less.
  `mint-cinnamon-iso` wants more room to breathe.
- Every one of these artifacts is hash-verified in the drill. A stick that installs from
  an unverified image is a guess wearing a progress bar.
- Nothing in this lesson writes to the candidate's disk. Booting is not installing.

## Exercise

Choose the ISO with a `SWITCH`, following §4 Switch/Case in
[[udos-guide-tech-20260129131100-UTC-L300AB75|tech/control-flow.md]] and this lesson's own rule (see "What to
notice" above: `mint-xfce-iso` for 4 GB or less, `mint-cinnamon-iso` wants more room).
Start from the record, not from a hope: `dell-2020-pc` has profile fit `cinnamon-full`, but
it records **no RAM figure** and no support facts, so the switch has three branches —
including the one that refuses to guess. For `dell-2020-pc` today the `DEFAULT` branch is
the expected result:

```
SWITCH ram_gb          # read from the record; "not recorded" for dell-2020-pc today
    CASE 4 or less:
        copy mint-xfce-iso onto the stick
    CASE more than 4:
        copy mint-cinnamon-iso onto the stick
    DEFAULT:           # RAM not recorded
        stop: capture first (Lesson 2); do not choose an ISO yet
END
```

1. Find all three media artifacts in [[packs/sonic-engineering/tech/software-library|tech/software-library.md]]:
   `ventoy-1.1.18-linux`, `mint-cinnamon-iso` and `mint-xfce-iso` — each `in-depot` with a
   digest — plus `sonic-ventoy-skin-1.1.18` if you apply the Step 4 skin.
2. Run the switch with the RAM the record actually holds. For `dell-2020-pc` today that is
   "not recorded", so the expected result is the `DEFAULT` branch: the switch stops and
   no ISO is chosen. Only a captured record with a real RAM figure may
   take the `mint-xfce-iso` or `mint-cinnamon-iso` branch — and only as the *choice* of
   file to copy, never as a claim about the machine.
3. Treat Step 5 as a stop gate, not a pass step: `dell-2020-pc` records
   `boot_from_usb: null`, `ventoy_compatible: null` and `flash_eligible: false`, so no boot
   or install is claimed for it until the record says otherwise.

**Pass if** the switch takes the branch the recorded RAM requires — for `dell-2020-pc`
today that is `DEFAULT` (stop; RAM not recorded) — all three artifacts are found
`in-depot` with digests, and you state the stop gate: `boot_from_usb` is `null`, so the
boot test waits.

**Record:** [[packs/sonic-engineering/tech/devices/dell-2020-pc|tech/devices/dell-2020-pc.md]] (dataset
`datasets/device-capabilities.json`); artifacts in
[[packs/sonic-engineering/tech/software-library|tech/software-library.md]] (dataset
`datasets/software-library.json`).

**Stop / not yet:** a stick can be built and hash-checked offline without touching the
candidate, but booting it is not earned by any record in the library today — every record
carries `boot_from_usb: null` and `ventoy_compatible: null`. Do not install from it.

Hash-checked media on a stick, built offline — and, for `dell-2020-pc` today, a switch
that stopped before any boot was claimed.

## What for

Because the machine you are reviving is often the machine you would have used to look up
how to revive it. Offline media is what breaks that dependency, and it is the same reason
the Depot exists at all.
