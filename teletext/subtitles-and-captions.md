---
title: Subtitles and captions
tags: [knowledge, teletext, accessibility, captions]
personal: false
---
# Subtitles and captions

The teletext service that outlived all the others is the one
most viewers never saw: subtitles and closed captions for deaf
and hard-of-hearing viewers, sent as a teletext page and boxed
over the picture by the receiver. News, weather and lottery
pages died with analogue television; caption pages moved into
digital broadcasts and are still there, in the same format.

## A page that is not a page

A subtitle is the same page sent again and again: a header
that erases the previous caption, then one or two rows of
text, each row 40 characters, marked to show only inside a
box over the picture, usually double height, with no header
line. The receiver displays nothing else from the page, so the
rest of the grid stays clear. Each new caption replaces the
last; timing is simply when the broadcaster sends the page.

The page number is a national convention, and getting it wrong
means no captions at all:

| Page | Where |
|---|---|
| 888 | United Kingdom and several European countries |
| 801 | Australia (the Austext captions page) |
| 150 | Germany, generally |
| 777 | Italy |

Australia is the local proof of longevity: when Seven closed
Austext on 30 September 2009, its closure notice stated that
closed captioning on page 801 would be unaffected, and it
continued. In digital broadcasts the same teletext subtitle
pages travel inside the transport stream, and in HD studio
files as OP-47 ancillary data — the page number is written
into every caption, so converting 801 material for a UK 888
delivery means rewriting the whole track, not renaming it.

## Craft rules that carry over

- Two lines, 40 columns, plain words: captions are read at
  speech speed, so [page craft](page-craft.md) applies double.
- Colour identifies speakers where the service uses it, but
  meaning must survive in plain text — see
  [colour and accessibility](colour-and-accessibility.md).
- Sound is content too: captions name speakers and describe
  significant sounds, not only dialogue.

## What uCode Mode 7 keeps

Accessibility is a page type, not an afterthought. A Mode 7
page set that carries timed text — lyrics, narration, alerts —
should reserve a captions page in the 800s, send erase-then-
text updates, and keep every caption inside the boxed,
double-height discipline. If the information pages are ever
stripped away, the captions page is the one that must remain.

Sources checked 2026-12-24: Austext closure notice and page
801 captioning history; OP-47 page-number conventions by
country (888 UK, 801 Australia, 150 Germany, 777 Italy);
teletext subtitle page structure (erase, box, double height).

[Teletext](README.md)
