---
title: Data types in uCode
tags: [knowledge, tech, ucode, programming]
personal: false
---
# Data types in uCode

uCode programs are BBC BASIC, and BBC BASIC wears its types on its
sleeve: the suffix of a variable name declares what it holds. There
is no separate declaration step — `age%` is an integer because of
the `%`, every time it appears.

> Canonical source: the uCode manual, Part 1 "Variables and Data
> Types" and the User Manual §4 (BASIC Fundamentals), in the uCode
> repo. This page is the knowledge-bank summary; the manual wins
> any disagreement.

## The three types

| Type | Suffix | Example | Holds |
|---|---|---|---|
| Integer | `%` | `age%`, `score%`, `lives%` | 32-bit signed whole numbers, -2,147,483,648 to 2,147,483,647 |
| String | `$` | `name$`, `title$`, `key$` | Text, up to 255 characters |
| Real | *(none)* | `speed`, `ratio`, `distance` | Floating-point numbers |

```bbcbasic
10 name$ = "Arthur Dent"
20 age% = 42
30 credits = 150.75
40 PRINT "Name:    "; name$
50 PRINT "Age:     "; age%; " Earth years"
60 PRINT "Balance: $"; credits
```

## Choosing a type

- **Count with integers.** Scores, lives, page numbers, loop
  counters and grid coordinates are whole things; `%` keeps them
  exact and makes overflow a visible event rather than a rounding
  surprise.
- **Measure with reals.** Distances, ratios, speeds and money with
  cents need the fraction. A real assigned to an integer variable
  is truncated toward zero, so convert deliberately (see below).
- **Label with strings.** Names, titles, keys and anything the
  reader sees verbatim. A string of digits is not a number:
  `"42"` will not add, it will concatenate or error.

The same stem can exist in all three types at once — `score%`,
`score` and `score$` are three different variables. That is legal
and occasionally handy, but in a shared program it is a trap for
the next reader; pick one stem per idea.

## Converting between types

- `INT(x)` truncates a real to an integer — the manual's damage
  function uses `INT(str% * 1.5)` to turn a scaled bonus back
  into whole points.
- `STR$(x)` renders a number as text for display or for building
  a string; `VAL(s$)` parses text back into a number.
- String functions carry the `$` suffix too: `STRING$(n, ch$)`
  repeats a character, `MID$` slices out a substring, and
  `LEN(s$)` returns its length as an integer.

## Arrays

A dimensioned array holds many values of one type under one name:
`DIM scores%(9)` reserves ten integer slots, `scores%(0)` to
`scores%(9)`. Arrays are how teletext page sets, grid cells and
inventories are stored — see [scope](scope.md) for how long they
live and who can see them.

## See also

- [Variables](variables.md) — naming and using variables
- [Functions and procedures](functions.md) — `DEF FN` and `DEF PROC`
- [Scope](scope.md) — `LOCAL` and variable lifetime
- [Control flow](control-flow.md) — branching and loops
