---
title: Backup automation
tags: [knowledge, tech, backup, automation]
personal: false
---
# Backup automation

A backup is a copy you have restored from, on a schedule you do
not have to remember. This entry is the general pattern behind
the planned entry in
[Daily automation script](daily-automation.md): what to copy,
where copies live, and how to prove they work. It pairs with
[Task manager pattern](task-manager.md) — both are systems whose
value is trust, and trust comes from the boring parts running
unattended.

## The 3-2-1 rule

- **3 copies** of anything that matters: the working copy plus
  two backups.
- **2 different media or systems**, so one failure mode (a dead
  disk, a corrupted filesystem, a locked account) cannot take
  every copy.
- **1 copy off-site** (or offline), so fire, theft, flood or
  ransomware at the main location is an inconvenience, not the
  end of the archive.

Offline counts as a location: a drive that is unplugged cannot
be encrypted by ransomware or deleted by a sync mistake. Cloud
sync alone is not a backup — sync faithfully replicates
deletions and corruption to every device, usually within
minutes. Versioned or snapshot backups, where yesterday's state
can be retrieved after today's mistake, are the point.

## What to include, what to skip

Include documents, photos, mail archives, keys and config that
cannot be re-downloaded, and the small state files other
systems depend on. Skip caches, build output and anything a
fresh install recreates — they inflate every run and slow the
restore. Decide by asking "if this disk died tonight, what
would I actually grieve or have to rebuild by hand?"

## Automation shape

1. **Scheduled, not remembered.** A timer (cron, launchd,
   systemd timer, or the backup tool's own scheduler) runs the
   job; a human remembering is a single point of failure.
2. **Incremental with retention.** Keep several restore points
   (for example daily for a week, weekly for a month, monthly
   for a year) so slow corruption discovered late still has a
   clean copy behind it.
3. **Encrypted before it leaves.** Off-site copies are
   encrypted with a key stored somewhere that is not only on
   the machine being backed up.
4. **Loud on failure, quiet on success.** A failed run must
   surface somewhere a human looks; a daily "success" message
   trains everyone to ignore the channel.
5. **Restore drills.** Periodically restore a sample file, then
   a whole folder, to a scratch location and open them. An
   untested backup is a hypothesis. Time the full restore once
   so recovery expectations are measured, not hoped.

## Failure modes

- **The backup disk that never leaves the desk** — same fire,
  same thief, same power surge.
- **Backing up to a nearly full target** that silently starts
  pruning the oldest restore points first.
- **One account for everything**, so losing the account loses
  the working copy and the backup together.
- **Keys only on the backed-up machine**, making the encrypted
  off-site copy permanently unreadable after the exact disaster
  it was for.

## See also

- [Daily automation script](daily-automation.md)
- [Task manager pattern](task-manager.md)
