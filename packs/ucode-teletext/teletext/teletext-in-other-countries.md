---
title: Teletext in other countries
tags: [knowledge, teletext, history, standards]
personal: false
---
# Teletext in other countries

The British system in [history](history.md) was not the only
teletext. Four rival systems were standardised together in 1986
as CCIR Teletext Systems A to D, and the differences between
them are a lesson in what a page format owes its readers:
character sets for real languages, graphics that fit the script,
and enough receivers in homes to matter.

## The four systems

| System | Name | Where | Fate |
|---|---|---|---|
| A | Antiope | France | Phased out for World System Teletext from 1989, gone early 1990s |
| B | World System Teletext | UK, most of Europe, Australia, NZ | The survivor; still broadcast in parts of Europe |
| C | NABTS / NAPLPS | United States, Canada | Short-lived network services in the mid-1980s |
| D | JTES | Japan (NHK, from 1983) | Built for kanji, katakana and hiragana |

Antiope, broadcast commercially on Antenne 2 from 1979, was in
some ways the cleverer design: a higher data rate, dynamic page
sizes and accented letters on a 40 by 25 grid. It also seeded
Minitel, the French videotex service that ran until 2012. But
clever lost to installed base — by the late 1980s roughly nine
million European sets carried UK-standard decoders against
about a hundred thousand Antiope sets in France, and French
broadcasters moved to System B.

North America's NABTS carried NAPLPS pages, a presentation
protocol with vector-style drawing commands rather than a fixed
character grid; CBS ExtraVision and NBC Teletext ran it in the
mid-1980s and it never reached mass adoption. Japan's JTES
solved a problem System B could not: a script with thousands of
characters needs dynamically redefinable character sets, sent
with the page, not a fixed ROM font.

## Names on the dial

System B services each had a local name readers still remember:
Videotext from ARD and ZDF in West Germany and Teletekst from
NOS in the Netherlands, both launched in 1980; Televideo from
RAI in Italy from 1984; Austext in Australia (see
[history](history.md)). Several never fully closed. German
stations broadly still carry teletext, NOS Teletekst remains
heavily used in the Netherlands on TV, web and app — NOS
rebuilt its underlying system in 2023 rather than retire it —
and services such as Italy's Televideo continue. France, by
contrast, now has no teletext on its national channels.

## What uCode Mode 7 keeps

- One grid, many languages: national character-set variants
  (Level 1.5) matter more than extra colours. A Mode 7 page
  should declare its character set, not assume English.
- Installed base beats elegance: pick the format readers'
  tools already render, then make pages worth reading.
- A service can outlive its carrier by moving to web and app
  while keeping page numbers — the address is the interface,
  as [navigation and page numbering](navigation-and-page-numbering.md)
  sets out.

Sources checked 2026-12-24: CCIR/ITU-R BT.653 system list and
service histories (Antiope, NABTS, JTES, Videotext, Teletekst,
Televideo); NOS Teletekst 2023 system replacement reporting.

[Teletext](README.md)
