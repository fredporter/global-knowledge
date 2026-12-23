---
title: Functions and procedures in uCode
tags: [knowledge, tech, ucode, programming]
personal: false
---
# Functions and procedures in uCode

Once a program repeats itself — drawing a banner, working out
damage, formatting a page header — that repetition wants a name.
BBC BASIC, and therefore uCode, gives it two: a **procedure**
(`PROC`) does something, a **function** (`FN`) works something
out and hands back a value.

> Canonical source: the uCode manual, Part 2 "Named Procedures"
> and "Named Functions", and the User Manual §4. This page is the
> knowledge-bank summary; the manual wins any disagreement.

## Procedures: do a job

A procedure is defined with `DEF PROC_name`, ended with
`ENDPROC`, and called by name. Parameters travel in brackets;
their suffixes declare their [types](data-types.md).

```bbcbasic
CLS
PROC_banner("THE DUNGEON ENTRANCE")
PRINT "You stand before a carved obsidian gateway."
PROC_banner("CHOOSE YOUR PATH")
END

DEF PROC_banner(title$)
  PRINT STRING$(40, "=")
  PRINT "  "; title$
  PRINT STRING$(40, "=")
ENDPROC
```

Definitions conventionally sit after the main program's `END`, so
execution never falls into them by accident.

## Functions: return a value

A function is defined with `DEF FN_name` and returns with an
assignment, `= result`, as its last act. It is used inside an
expression, exactly where a value is needed:

```bbcbasic
INPUT "Enter weapon base damage: ", base%
INPUT "Enter strength bonus: ", str%
total_dmg% = FN_calculate_damage(base%, str%)
PRINT "Total inflicted damage: "; total_dmg%
END

DEF FN_calculate_damage(base%, str%)
  LOCAL bonus%
  bonus% = INT(str% * 1.5)
  = base% + bonus%
```

## Which one?

| Question | Answer |
|---|---|
| Does it print, draw, move or change the world? | Procedure |
| Does it compute one value from its inputs? | Function |
| Would you want to test it by printing its result? | Function |
| Does it need several results? | Procedure, or rethink — one value per function keeps callers honest |

Keep each definition to one job and name it for that job:
`PROC_draw_box`, `FN_calculate_damage`. A name that needs "and"
in it is two definitions wearing a trench coat.

## Parameters and locals

Parameters are local to the definition — changing `title$`
inside `PROC_banner` does not touch the caller's variable.
Scratch variables are not automatic, though: declare them
`LOCAL`, or they are shared with the whole program. That
distinction is the whole subject of [scope](scope.md).

## See also

- [Data types](data-types.md) — `%`, `$` and real suffixes
- [Scope](scope.md) — `LOCAL` and variable lifetime
- [Control flow](control-flow.md) — branching and loops
- [Variables](variables.md) — naming and using variables
