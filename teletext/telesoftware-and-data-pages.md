---
title: Telesoftware and data pages
tags: [knowledge, teletext, software, history]
personal: false
---
# Telesoftware and data pages

Telesoftware is software at a distance: programs and data sent
as teletext pages, captured by a computer with a teletext
adapter instead of read by a person on a television. It is the
clearest proof that a teletext page is a packet, not a picture —
the same carousel that carried news headlines carried complete,
runnable programs, free, to anyone in the broadcast footprint.

## How the BBC service worked

The BBC ran telesoftware inside Ceefax on BBC2 from page 700,
for the BBC Micro and later IBM PC compatibles, roughly 1983 to
1989. The magazine mixed two kinds of page:

- Human-readable pages any teletext set could show: 700 the
  index, 701 computing news, 703 a diary of events, 704 news
  for education, 710 the week's BBC Micro software list, 711
  full details of each program, 712 next week's list, and
  740 to 742 the same three for PC compatibles.
- Machine-readable pages only a computer could use: the files
  themselves, split across carousel subpages and reassembled by
  the adapter software (Acorn's TFS, the BBC's ATS).

The files were complete BASIC programs, plain text, procedures
to add to your own programs and data for special equipment.
Each week's software was generally transmitted for a week, then
replaced. Downloading needed a teletext adapter connected to
the computer — a teletext television would not do — and a good
aerial, because a missed subpage meant waiting for the carousel
to come round again. The same delivery idea carried satellite
weather images for download, and other channels served other
home computers through their own adapters.

## Why it matters

- Broadcast is a distribution channel with no per-reader cost
  and no return path. The catalogue page, the schedule and the
  checksum discipline all exist because the sender cannot know
  who received what.
- The index is part of the format. Pages 710 to 712 are a
  release manifest a human can read before the machine fetches
  anything: name, description, this week, next week.
- Error handling is waiting. Pages repeat in the carousel, so
  a receiver that missed a block simply holds on for the next
  cycle — the [navigation](navigation-and-page-numbering.md)
  model applied to files.

## What uCode Mode 7 keeps

Mode 7 page sets and uCode program distribution follow the
same shape: a numbered index page a person can read, payload
pages a machine can reassemble, and repetition instead of a
handshake. A data page should declare what it carries, which
program or dataset it belongs to, and how a receiver knows it
is complete — see [patterns](patterns.md) and the
[authoring checklist](authoring-checklist.md).

Sources checked 2026-12-24: BBC "A Beginners Guide to
Telesoftware" (page list, adapters, ATS/TFS); Ceefax
telesoftware archive listings, 1987 to 1989 disks.

[Teletext](README.md)
