---
title: Teletext character set and mosaic
tags: [knowledge, teletext, characters, mosaic]
personal: false
---
# Teletext character set and mosaic

Level 1 teletext — the 1976 specification that became World
System Teletext — is a grid of character cells. Understanding
three rules explains almost every teletext page ever made:
attributes occupy cells, colour changes apply after their cell,
and graphics are built from 2 by 3 blocks inside a cell.

## The grid

- 40 columns. Row 0 is the header row (page number, service name,
  clock); rows 1 to 24 are the page body, so a full screen shows
  25 rows. Row 24 is conventionally the Fastext link row.
- A page is therefore at most 1,000 cells — about a kilobyte.
  Small enough to broadcast in a carousel, store anywhere, and
  diff in version control.
- Text is a single fixed-width typeface. There are no font sizes;
  emphasis comes from colour, double height and position.

## The eight colours

Black, red, green, yellow, blue, magenta, cyan and white — the
corners of the RGB cube, nothing between. Foreground text uses
seven of them (black text is invisible on the default black
background and exists for reversed panels); backgrounds use all
eight. Default at the start of every row: white on black, single
height, no flash, no conceal. Attributes reset per row, so every
row must re-declare its colours.

## Control codes are spacing attributes

Codes below the printable range switch colour, switch between
text and graphics, set background, double height, flash, conceal
or hold. Crucially, each control code occupies a whole cell and
displays as a space (or as the held mosaic, below). Colour and
mode changes take effect from the next cell; background, size,
flash and conceal take effect at their cell. Practical
consequences for authors:

- Changing colour mid-line costs a blank column. Budget for it.
- A coloured panel needs a background code at its left edge and a
  black-background code where it ends, each eating a cell.
- Double height swallows the row below: the lower row's content
  is not shown, so headlines cost two rows and the row beneath
  must be left empty of anything that matters.
- Flash alternates the cell with the background. Use it for
  genuine alerts only; a flashing page is an unreadable page.
- Conceal hides text until the viewer presses reveal — the
  classic quiz-answer trick. Never conceal essential content.

## Mosaic graphics

In graphics mode most codes draw a 2 by 3 matrix of blocks —
sextants — inside the cell: six sub-pixels, each on or off, in
the current colour. A full page of mosaics is an 80 by 72 block
canvas. Two flavours:

- Contiguous: blocks touch, for solid shapes, bars and weather
  maps.
- Separated: blocks shrink with gaps between them, for texture,
  charts and anything that must not look like a solid slab.

Capital letters and digits still display as text inside graphics
mode, which is how maps carry labels. Hold mosaics replaces the
blank cell of a control code with the most recent mosaic
character, letting a graphic continue across a colour change
without a gap.

## Authoring rules of thumb

1. Draw graphics on the 80 by 72 block grid, then check the
   result at cell level for stray control-code blanks.
2. Keep text and graphics in separate bands where possible;
   mixing them cell by cell is where pages break.
3. One colour change per visual idea. Every change costs a cell
   and a reader's attention.
4. Test the plain-text fallback: strip colour and mosaics and
   confirm the page still says everything essential. See
   [colour and accessibility](colour-and-accessibility.md).

[Teletext](README.md) · [Patterns](patterns.md)
