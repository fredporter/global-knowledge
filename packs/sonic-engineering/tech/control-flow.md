---
uid: udos-guide-tech-20260129131100-UTC-L300AB75
title: Control Flow in uCode
tags: [knowledge, tech, ucode, programming]
status: living
updated: 2026-12-24
personal: false
---
# Control Flow in uCode

Control flow is the order a program's statements run in: straight
down by default, branching when a decision is needed, and looping
when work repeats. In uCode, programs are BBC BASIC, so the
structured constructs are `IF … THEN … ELSE … ENDIF`,
`FOR … NEXT`, `REPEAT … UNTIL` and `WHILE … ENDWHILE` — there is
no `SWITCH`, `BREAK`, `CONTINUE` or bare `END`-closes-everything
syntax. See [variables](variables.md) for the values these
constructs test and update.

> Canonical source: the uCode manual, Part 2 "Flow of Control,
> Loops & Logic" and the User Manual §4 (BASIC Fundamentals), in
> the uCode repo. This page is the knowledge-bank summary; the
> manual wins any disagreement. Earlier editions of this page
> taught a non-canonical `SWITCH`/`CASE`, `FOR … FROM`, `BREAK` /
> `CONTINUE` and `FUNCTION … RETURN` syntax, with invented
> `[ASSISTANT|…]` / `[MEMORY|…]` calls; none of that runs in
> uCode and it has been removed.

## Decisions: IF … THEN … ELSE … ENDIF

```bbcbasic
10 INPUT "Enter player health (0-100): ", hp%
20 IF hp% <= 0 THEN
30   PRINT "Player has fallen! Game Over."
40 ELSE
50   PRINT "Player survives with "; hp%; " HP remaining."
60 ENDIF
```

The multi-line form closes with `ENDIF`, not `END` — `END` stops
the whole program. A short decision fits on one line with no
`ENDIF`: `IF hp% <= 0 THEN PRINT "Game Over" ELSE PRINT "Alive"`.

Equality is a single `=`, as in `IF score% = 100 THEN …`; `==`
is not BBC BASIC. The full operator set:

| Operator | Meaning | Example |
|---|---|---|
| `=` | Equal to | `IF score% = 100` |
| `<>` | Not equal to | `IF name$ <> ""` |
| `<` / `>` | Less than / greater than | `IF x% < 0 OR x% > 39` |
| `<=` / `>=` | Less/greater than or equal | `IF level% >= 5` |
| `AND` | Both true | `IF hp% > 0 AND mana% > 10` |
| `OR` | Either true | `IF key$ = "Q" OR key$ = "q"` |
| `NOT` | Negation | `IF NOT game_over%` |

A flag is an integer used as true/false (see
[variables](variables.md)), so `IF found% THEN …` tests it
directly — there is no separate boolean type and no `TRUE` /
`FALSE` literal to assign.

### Choosing between several branches

There is no `SWITCH`/`CASE` in the manual's construct set. A
menu or a graded result is a chain of nested `IF`s in the `ELSE`
branch, each level closing with its own `ENDIF`:

```bbcbasic
10 INPUT "Temperature: ", temp
20 IF temp > 30 THEN
30   PRINT "Hot. Stay hydrated."
40 ELSE
50   IF temp > 20 THEN
60     PRINT "Pleasant weather."
70   ELSE
80     IF temp > 10 THEN
90       PRINT "Cool. Bring a jacket."
100    ELSE
110      PRINT "Cold. Bundle up."
120    ENDIF
130  ENDIF
140 ENDIF
```

Indent each level so the nesting — and which `ENDIF` closes
which `IF` — can be read at a glance. Order the tests from the
most specific bound downwards, as above; a test placed after a
wider one that already catches its cases never runs.

## Counted loops: FOR … NEXT

When the number of repetitions is known in advance:

```bbcbasic
10 REM Print the 7 times table
20 FOR i% = 1 TO 10
30   PRINT i%; " x 7 = "; i% * 7
40 NEXT i%
```

`STEP` sets the increment, including counting down:

```bbcbasic
10 REM Rocket countdown
20 FOR countdown% = 10 TO 1 STEP -1
30   PRINT countdown%; "..."
40 NEXT countdown%
50 BEEP
60 PRINT "BLAST OFF!"
```

The loop variable is an ordinary variable (note the `%`): the
`FOR` line assigns its start value, each `NEXT` adds the step
and tests against the end value. Do not assign to the loop
variable inside the body to steer the loop — restructure with a
condition or a different construct instead, so the count stays
readable from the `FOR` line alone. There is no `FOR … FROM`
form and no for-each over a collection; a collection is a
dimensioned array walked by index, `FOR i% = 0 TO 9` over
`cities$(i%)`.

## Conditional loops: REPEAT and WHILE

`REPEAT … UNTIL` tests at the bottom, so the body always runs at
least once — the natural shape for input-until-done:

```bbcbasic
10 score% = 0
20 REPEAT
30   INPUT "Enter a number to add (0 to finish): ", num%
40   score% = score% + num%
50   PRINT "Current total: "; score%
60 UNTIL num% = 0
70 PRINT "Final score: "; score%
```

`WHILE … ENDWHILE` tests at the top, so the body may run zero
times — the shape for "keep going while this holds":

```bbcbasic
10 power% = 100
20 WHILE power% > 10
30   PRINT "System operational. Power at "; power%; "%"
40   power% = power% - 25
50 ENDWHILE
60 PRINT "Warning: Emergency reserves engaged!"
```

Choosing between them is choosing when the test happens. If the
first pass must happen before any test is possible (prompting
for the value the test examines), use `REPEAT`. If running the
body even once when the condition is already false would be
wrong, use `WHILE`. Every conditional loop needs a statement in
the body that moves the tested value towards the exit —
`power% = power% - 25` above — or it runs forever.

## Leaving early, without BREAK

BBC BASIC here has no `BREAK` or `CONTINUE`. The structured
equivalents are a flag in the loop condition and an `IF` around
the part of the body to skip:

```bbcbasic
10 REM Stop at the first empty slot
20 DIM slot$(9)
30 i% = 0
40 found% = 0
50 WHILE i% <= 9 AND NOT found%
60   IF slot$(i%) = "" THEN found% = -1 ELSE i% = i% + 1
70 ENDWHILE
80 IF found% THEN PRINT "Free slot: "; i% ELSE PRINT "Full"
```

Skipping one pass is the same idea inverted: wrap the work in
`IF` on the cases to keep, rather than jumping over the cases
to drop. Early-exit guard clauses in a procedure follow the
same pattern — test the bad cases first and structure the rest
inside the `ELSE`, instead of returning from the middle. See
[functions and procedures](functions.md) for `DEF PROC` /
`DEF FN` and [scope](scope.md) for `LOCAL`.

## Nesting

Loops and decisions nest freely; the classic case is a grid,
where the inner loop runs in full for each outer step:

```bbcbasic
10 FOR row% = 1 TO 5
20   FOR col% = 1 TO 5
30     PRINT "#";
40   NEXT col%
50   PRINT
60 NEXT row%
```

Five outer steps of five inner steps print 25 cells. Keep
nesting shallow enough to indent honestly — past about three
levels, lift the inner block into a named `PROC` so each level
can be read on its own.

## Common errors

- **Closing with `END`** — `END` terminates the program.
  `IF` closes with `ENDIF`, `WHILE` with `ENDWHILE`, `FOR`
  with `NEXT`, `REPEAT` with `UNTIL`.
- **`==` for equality** — BBC BASIC compares with `=` and
  distinguishes with `<>`.
- **A loop that never exits** — the tested variable is never
  updated in the body, or is updated away from the exit value.
  Trace one pass by hand before running.
- **Testing after a wider test** — in a nested-`IF` chain, a
  narrow bound placed below a wider one is unreachable.
- **Invented constructs** — `SWITCH`, `BREAK`, `CONTINUE`,
  `FOR … FROM`, `FUNCTION … RETURN` and `TRUE`/`FALSE`
  literals belong to other languages; they do not run here.

## Try it

Write the countdown with `FOR … STEP -1`, then rewrite it as a
`WHILE` loop and check both print the same sequence. Then take
the temperature chain above, add a branch for exactly freezing,
and confirm the new test sits where it can actually be reached.

## See also

- [Variables](variables.md) — assignment, suffix types, flags
- [Data types](data-types.md) — `%`, `$` and reals in full
- [Functions and procedures](functions.md) — `DEF FN` and `DEF PROC`
- [Scope](scope.md) — `LOCAL` and variable lifetime
