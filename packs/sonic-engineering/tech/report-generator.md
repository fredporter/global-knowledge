---
title: Report generator pattern
tags: [knowledge, tech, automation, reporting]
personal: false
---
# Report generator pattern

A report generator turns records that already exist — task
lists, logs, counts, sales, sensor readings — into a short,
dated summary a person can read in minutes and act on. This is
the general pattern behind the planned entry in
[Daily automation script](daily-automation.md). The generator
never invents numbers: every figure in the report traces back
to a source record, and a figure that cannot be traced is
left out or marked missing, never estimated silently.

## The shape

1. **Fixed window.** Daily, weekly or monthly, always the same
   boundaries, so two reports can be compared without mental
   arithmetic. State the window and the timezone in the report
   itself; a "last week" that depends on when it was run is
   not a window.
2. **Gather, don't scrape.** Read the structured sources
   (the task list behind [Task manager pattern](task-manager.md),
   the log file, the export) rather than re-typing from a
   screen. If a source is unavailable, the report says so in
   place of that section — an absent section reads as zero.
3. **Aggregate honestly.** Totals, counts and rates, each with
   its denominator. A rate without its base ("up 20%") hides
   whether that is 5 to 6 or 500 to 600. Restated or late
   data is flagged as restated, not quietly rewritten into
   history.
4. **Compare like with like.** Previous window, same window
   last year, or target — pick the comparisons once and keep
   them stable. Changing the comparison set each run makes
   every trend look like whatever the author hoped.
5. **Exceptions first.** What broke, what is overdue, what
   crossed a threshold, then the routine numbers. A report
   that buries the one urgent item under forty healthy ones
   trains its reader to skim past all of them.
6. **One page by default.** Detail belongs in an appendix or
   a linked file. If the summary needs scrolling, it is two
   reports wearing one title.

## Cadence and delivery

Generate on a schedule, not on request, so gaps are visible:
a missing Monday report is itself a signal. Keep every
generated report as a dated file, never overwrite the
previous one — the archive is what makes next month's
comparison possible, and it is also the audit trail when a
number is questioned. Back the archive up with the rest of
the records; see [Backup automation](backup-automation.md).

## Failure modes

- **Vanity metrics.** Numbers chosen because they always go
  up. If a figure cannot change a decision, it is decoration.
- **Silent zeroes.** A failed gather rendering as 0 instead
  of "no data". Zero is a measurement; missing is a fault.
- **Window drift.** "Last 7 days" computed from run time, so
  a late run quietly shifts every boundary.
- **Hand-edited outputs.** Fixing a number in the report
  instead of in the source guarantees the same error returns
  next run, with no record of the correction.
- **Report sprawl.** A new report for every question until
  nobody knows which one is canonical. Retire one when
  adding one.

## See also

- [Daily automation script](daily-automation.md)
- [Task manager pattern](task-manager.md)
- [Backup automation](backup-automation.md)
- [Menu system pattern](menu-system.md)
