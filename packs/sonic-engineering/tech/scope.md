---
title: Variable scope in uCode
tags: [knowledge, tech, ucode, programming]
personal: false
---
# Variable scope in uCode

Scope answers two questions about a variable: who can see it, and
how long does it live? In BBC BASIC — and therefore uCode — the
default answer is "everyone, for the whole run". `LOCAL` is how a
[procedure or function](functions.md) opts out of that default
for its own scratch work.

> Canonical source: the uCode manual, Part 2 "Local Variables
> with `LOCAL`", and the User Manual §4. This page is the
> knowledge-bank summary; the manual wins any disagreement.

## The default: global

A variable assigned in the main program is visible everywhere,
including inside every `PROC` and `FN`. That is convenient for
genuine program state — `score%`, `lives%`, the current page —
and hazardous for scratch variables, because a helper that
reuses a common name like `row%` silently rewrites the caller's
`row%` mid-loop.

## LOCAL: private scratch space

Declaring a variable `LOCAL` inside a definition gives that call
its own copy, initialised to zero (or empty for strings), which
vanishes on return. The main program's variable of the same name
is untouched:

```bbcbasic
DEF PROC_draw_box(w%, h%)
  LOCAL row%, col%
  FOR row% = 1 TO h%
    FOR col% = 1 TO w%
      PRINT "#";
    NEXT col%
    PRINT
  NEXT row%
ENDPROC
```

Parameters are already local in this sense — `w%` and `h%` above
belong to the call, not the caller. `LOCAL` extends the same
protection to variables the definition invents for itself.

## Recursion and re-entry

Because each call gets fresh locals, a function can call itself:
every level keeps its own `LOCAL` values while the level below
runs. Without `LOCAL`, recursion overwrites its own scratch
space on the way down and returns nonsense on the way up. The
same applies when a procedure calls another that happens to use
the same scratch names.

## Rules of thumb

- **State is global, scratch is local.** If the whole program
  must agree on it, one global; if only this definition cares,
  `LOCAL` it.
- **Declare locals first.** `LOCAL` lines at the top of the
  definition, before any use, so a reader can see the private
  names at a glance.
- **Arrays are program-wide tables.** Dimension them once, up
  front (`DIM scores%(10)` reserves eleven slots, 0 to 10), and
  pass indexes around rather than re-dimensioning inside helpers.
- **Names still matter.** `LOCAL` prevents collisions; it does
  not make `x%` a good name. `row%` and `col%` say what they are.

## See also

- [Functions and procedures](functions.md) — `DEF FN` and `DEF PROC`
- [Data types](data-types.md) — `%`, `$` and real suffixes
- [Variables](variables.md) — naming and using variables
- [Control flow](control-flow.md) — branching and loops
