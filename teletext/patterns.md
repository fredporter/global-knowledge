---
title: Teletext patterns
tags: [knowledge, teletext, patterns]
personal: false
---
# Teletext patterns

Reusable grid patterns for Mode 7 pages. Each pattern records
its row budget, colour use and plain-text fallback. Sketches are
drawn at true 40-column width; row 0 is the header, row 24 the
Fastext link row. Colour is named in brackets where it carries
meaning. See [character set and mosaic](character-set-and-mosaic.md)
for why control codes eat cells.

## Header and link row (every page)

```text
P100  TELETEXT          Fri 24 Dec 02:00
[body rows 1-23]
[red]News  [green]Sport [yellow]Weather
```

Row 0: page number left, service name, date and clock right —
the reader always knows where and when they are. Row 24: four
Fastext labels, about nine characters each, fixed colour order.
Fallback: header prints as a title line; links print with page
numbers.

## Index page

```text
        [cyan]INDEX
 News headlines ............ 101
 Sport ..................... 200
 Weather ................... 300
 Listings .................. 400
 Money ..................... 500
 Help ...................... 899
```

Dot leaders carry the eye from title to number. One section per
row, double-height title, generous blank rows: an index is a map,
not a list to fill. Fallback: identical without colour.

## News page

```text
[double height]Storm crosses coast
[cyan]Updated 01:40
Body text in white, short lines,
one fact per line where possible.
[green]More weather 300
```

Headline double height (two rows), timestamp in a secondary
colour, body white on black, one onward reference at the foot.
Never more than about 120 words; overflow goes to a subpage or a
numbered follow-up page, not smaller thinking in the same space.

## Weather page

```text
BRISBANE        [yellow]sun  [cyan]24-31
SYDNEY          [cyan]rain   [cyan]19-24
MELBOURNE       [white]cloud [cyan]14-20
PERTH           [yellow]sun  [cyan]21-35
```

One city per row, condition word always present — mosaic sun and
rain icons may decorate but never replace the word. Temperatures
right-aligned in a fixed column so the eye can scan. Fallback:
the table is already plain text.

## Listings and tables

```text
TIME  PROGRAMME              CH
18:00 News                   7
18:30 Weather report         7
19:00 Film: The Long Yard    7
```

Fixed columns, left-aligned text, right-aligned numbers, header
row in cyan. If a column needs wrapping, the table is too wide:
drop a column or split the page. Alternate row colours only to
separate groups, never as zebra decoration.

## Alert banner

```text
[red background, white text]
  WARNING: FLOODWATCH IN FORCE
  See page 310 for river heights
```

Full-width reversed panel, two rows maximum, plain words, one
page reference. Flash is reserved for this pattern alone and
even here a steady panel usually serves better. Fallback: the
word WARNING carries the meaning without colour.

## Mosaic illustration band

Reserve a band of rows (commonly rows 2 to 9) for a contiguous
mosaic graphic with a one-line caption beneath. Keep text out of
the band; labels inside graphics use capitals only. Fallback:
caption plus alt text in brackets describes the image; no
information lives only in the blocks.

## Quiz and concealed answer

Question in white, answer concealed on its own row with a
"press reveal" prompt. The one pattern where conceal is correct.
Fallback: answer printed after a fold marker, never inline.

Status: pattern catalogue v1. Expansion queue: rendered Mode 7
fixture examples for each pattern, checked against the
[authoring checklist](authoring-checklist.md).

[Teletext](README.md) · [Page craft](page-craft.md)
