---
title: Teletext authoring checklist
tags: [knowledge, teletext, checklist, authoring]
personal: false
---
# Teletext authoring checklist

The pre-publish pass for a Mode 7 page. Run top to bottom; a
page that fails any line is not ready, however good it looks.

## Address and structure

- [ ] Page number allocated in the right magazine range, index
      pages updated (see
      [navigation and page numbering](navigation-and-page-numbering.md)).
- [ ] Reachable in three jumps from page 100.
- [ ] One subject; headline fits double height without
      abbreviation soup.
- [ ] Row 0 header correct: number, service, date, clock.
- [ ] Row 24 Fastext labels fit, fixed colour order, targets
      exist or are marked (planned).

## Grid and attributes

- [ ] No line exceeds 40 columns, counting control-code cells.
- [ ] Every row re-declares its colours (attributes reset per
      row).
- [ ] Double-height rows have nothing essential in the row
      beneath.
- [ ] Colour changes budgeted: each costs a blank cell.
- [ ] Mosaics checked at cell level; hold mosaics where a
      graphic crosses a colour change.

## Words

- [ ] First body line carries the key fact.
- [ ] Lines break at phrase boundaries; no hyphenation.
- [ ] Numbers as digits, 24-hour times, updated timestamp on
      factual pages.
- [ ] Cross-references give number and short title together.
- [ ] Ends with an onward reference or an honest "ends".

## Colour and access

- [ ] Body text white, yellow, cyan or green on black; no blue
      words; no vibrating colour pairs.
- [ ] Colour never the only carrier of meaning.
- [ ] No flashing body text; conceal only for optional reveals.
- [ ] Plain-text fallback read aloud end to end and still
      complete (see
      [colour and accessibility](colour-and-accessibility.md)).

## Subpages

- [ ] Each subpage titled and marked with its position, such as
      3/5, and understandable on its own.
- [ ] Most important subpage first; carousel six or fewer.

[Teletext](README.md) · [Patterns](patterns.md)
