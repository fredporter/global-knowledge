---
title: Menu system pattern
tags: [knowledge, tech, automation, interface]
personal: false
---
# Menu system pattern

A menu system is the smallest useful interface: a short list
of named choices, one keypress or tap to pick, and a clear
way back. This is the general pattern behind the planned
entry in [Daily automation script](daily-automation.md) —
the same shape serves a teletext page index, a terminal
launcher and a phone home screen. Menus beat command lines
for infrequent tasks (nothing to memorise) and lose to them
for frequent ones (nothing to search); pick per task, not
per fashion.

## The rules that keep menus usable

1. **Seven-ish choices per level.** Beyond about nine items,
   group them under a named submenu rather than lengthening
   the list. A menu that needs scrolling needs structure.
2. **Name the destination, not the mechanism.** "Weekly
   report" not "Run report.sh". The label is a promise about
   what happens next; keep it in the reader's vocabulary.
3. **Stable order.** Frequent and safe first, destructive
   last and visually separated. Never re-sort a menu between
   visits — muscle memory is the whole point of a menu, and
   an item that moves is an item that gets mis-picked.
4. **Number or letter every item** where a keyboard exists,
   so selection is one keystroke and can be spoken aloud
   ("press 4") in instructions. Keep the key with the item
   even if the order changes in a later edition.
5. **Always a way back.** Back, home and quit on every level,
   in the same place. A menu with no exit is a trap, and
   users who feel trapped stop exploring.
6. **Show state, don't hide it.** Mark the current selection,
   grey out unavailable choices with the reason nearby, and
   confirm destructive picks by naming the thing being
   destroyed. A disabled item with no explanation reads as a
   bug.
7. **Depth over breadth, but shallow.** Two or three levels
   is plenty. If a choice needs four levels of menus, it
   needs a search box or a direct shortcut instead.

## Menus as documents

A menu defined as data — a list of label, key and target —
can be rendered anywhere: printed, paged as teletext, or
drawn by a script. Keeping the definition separate from the
drawing is what lets the same choices appear on a 40-column
page and a wide screen without forking the content. Generated
menus (from a folder listing, a task list, a feed index)
follow the same rules; sort them deterministically and cap
the count, with an explicit "more" entry rather than silent
truncation.

## Failure modes

- **The junk-drawer menu.** Every new feature appended until
  the list is a scroll of unrelated verbs. Group or retire.
- **Cute labels.** Names that need a legend. If a first-time
  reader cannot predict the destination, rename it.
- **Modal dead ends.** A submenu whose only exit is quitting
  the whole system.
- **Hidden destructive items.** Delete sitting between two
  everyday choices, one slip away.
- **Menus for experts' daily work.** Forcing a five-level
  walk for a task done fifty times a day; give it a shortcut
  and keep the menu for discovery.

## See also

- [Daily automation script](daily-automation.md)
- [Report generator pattern](report-generator.md)
- [Task manager pattern](task-manager.md)
