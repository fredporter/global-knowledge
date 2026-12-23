---
title: Teletext navigation and page numbering
tags: [knowledge, teletext, navigation]
personal: false
---
# Teletext navigation and page numbering

A teletext service is addressed like a book that reprints itself
forever: three-digit page numbers, grouped into magazines, with
subpages cycling underneath. Mode 7 keeps the same addressing so
pages stay memorable, speakable and printable on paper.

## Magazines and page numbers

The first digit is the magazine (1 to 8); the full number runs
100 to 899. Numbers ending in 00 are section indexes by
convention, and 100 is the master index — the front door every
service shares. A typical allocation, adapted from broadcast
practice:

| Range | Section |
|---|---|
| 100 | Master index |
| 101–199 | News and headlines |
| 200–299 | Sport |
| 300–399 | Weather |
| 400–499 | Listings and guides |
| 500–599 | Money and markets |
| 600–699 | Reference and library |
| 700–799 | Community and notices |
| 800–899 | Subtitles, help and system pages |

Rules that keep the map honest:

- Every page is reachable in three jumps from 100: index, section
  index, page. If it needs a fourth jump, the section needs
  splitting.
- A number, once published, keeps its meaning. Retired pages say
  so and point onward; numbers are never silently reused.
- Index pages list numbers, not just titles. The number is the
  address a reader can type, say aloud or write down.

## Subpages and carousels

A page number can carry subpages that cycle automatically — the
carousel. Broadcast viewers waited for their subpage to come
round; Mode 7 readers can step and hold. Either way the craft
rules are the same:

- Each subpage stands alone. A reader may land on subpage 3 of 5
  first, so every subpage carries the page title and its own
  position marker, for example "3/5".
- Order subpages by importance, not by writing order. Many
  readers see only the first.
- Keep carousels short. Beyond about six subpages, split into a
  new page number and link from the section index.

## Fastext and link rows

Row 24 carries four coloured links — red, green, yellow, cyan —
matched to four keys on the remote. They are the page's "next
actions": typically back to section, related page, index, and
help. Labels must fit their quarter of the row (about nine
characters each) and the colour order never changes, so regular
readers navigate by position and colour without reading. In
plain-text fallback the same four links print as numbered
references with their page numbers. See
[[teletext/patterns|Patterns]] for the link-row layout.

## Cross-references in prose

Inside page text, refer to other pages by number and short title
together — "Weather 300" — never by title alone. A title tells
the reader what; the number tells them how to get there. Planned
pages are marked (planned) with no number promised until the
page exists.

[Teletext](README.md) · [Page craft](page-craft.md)
