---
uid: udos-guide-tech-20260129131800-UTC-L300AB82
title: Variables in uCode
tags: [knowledge, tech, ucode, programming]
status: living
updated: 2026-12-24
personal: false
---
# Variables in uCode

A variable is a named box that holds one value while a program
runs. In uCode, programs are BBC BASIC, so there is no separate
declaration step and no `SET` keyword: assignment itself creates
the variable, and the suffix on its name declares its type —
`age%` integer, `name$` string, `speed` real. See
[data types](data-types.md) for the three types in full.

> Canonical source: the uCode manual, Part 1 "Variables and Data
> Types" and the User Manual §4 (BASIC Fundamentals), in the uCode
> repo. This page is the knowledge-bank summary; the manual wins
> any disagreement. Earlier editions of this page taught a
> non-canonical `SET name = value` / `$name` syntax; that syntax
> does not run in uCode and has been removed.

## Assigning and reading

```bbcbasic
10 name$ = "Alice"
20 age% = 25
30 credits = 150.75
40 PRINT "Name: "; name$
50 PRINT "Age:  "; age%
60 age% = age% + 1
70 PRINT "Next birthday: "; age%
```

Reading a variable is just naming it — there is no `$` prefix
form. The `$` belongs at the *end* of a string variable's name,
as in `name$`; writing `$name` is a syntax error, not a lookup.

## Naming rules

- Names start with a letter and may contain letters and digits:
  `score%`, `player1$`, `gridX%`.
- The suffix is part of the name and fixes the type: `%` integer,
  `$` string, no suffix real. `score%`, `score` and `score$` are
  three different variables — legal, but a trap for the next
  reader, so use one stem per idea.
- Reserved words (`PRINT`, `IF`, `FOR`, `END`, …) cannot be
  variable names.
- Pick names that say what the box holds: `lives%` over `l%`,
  `title$` over `t$`. Teletext pages and grid code are read far
  more often than they are written.

## Updating: counters, totals, flags

```bbcbasic
10 counter% = 0
20 REPEAT
30   counter% = counter% + 1
40   PRINT "Iteration: "; counter%
50 UNTIL counter% >= 5
```

An accumulator adds each new value into a running total
(`total% = total% + value%` inside a loop), and a flag is an
integer used as true/false: `found% = 0` for no, `found% = -1`
(or any non-zero value) for yes, tested with `IF found% THEN …`.
BBC BASIC has no separate boolean or list type; a collection of
values is a dimensioned array — `DIM cities$(9)` reserves ten
string slots, `cities$(0)` to `cities$(9)`.

## Strings and numbers together

Strings join with `+`: `full$ = first$ + " " + last$`. Numbers
become text with `STR$` and text becomes a number with `VAL`;
adding a number to a string directly is a type error, so convert
deliberately rather than hoping. `LEN(s$)` gives a string's
length, `MID$` slices it, and `STRING$(n, ch$)` repeats a
character — handy for teletext rules and borders.

## Lifetime and scope

A variable lives from its first assignment until the program
ends, unless it is declared `LOCAL` inside a procedure or
function, in which case it belongs to that call alone. There is
no block scope and no delete command: to "clear" a variable,
assign it a fresh value (`name$ = ""`, `count% = 0`). See
[scope](scope.md) for `LOCAL`, parameters and recursion, and
[functions and procedures](functions.md) for `DEF FN` / `DEF PROC`.

## Common errors

- **Type mismatch** — assigning text to a `%` variable, or adding
  a number to a string. Check the suffix; convert with `VAL` /
  `STR$`.
- **Overflow** — an integer past ±2,147,483,647. Counters that
  can grow without bound belong in a real.
- **The wrong stem** — updating `score` while printing `score%`.
  One stem per idea prevents the whole class.
- **Reading before assigning** — BBC BASIC quietly starts
  numeric variables at 0 and strings at `""`, so a typo'd name
  fails silently as a fresh variable. Initialise explicitly at
  the top of the program.

## Try it

```bbcbasic
10 REM Temperature converter
20 celsius = 25
30 fahrenheit = celsius * 9 / 5 + 32
40 PRINT celsius; " C = "; fahrenheit; " F"
```

Then store a name, an age and a city, print them back in one
sentence built with `+` and `STR$`, and add one to the age.

## See also

- [Data types](data-types.md) — `%`, `$` and reals in full
- [Control flow](control-flow.md) — branching and loops
- [Functions and procedures](functions.md) — `DEF FN` and `DEF PROC`
- [Scope](scope.md) — `LOCAL` and variable lifetime
