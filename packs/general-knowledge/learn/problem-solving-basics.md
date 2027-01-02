---
title: Problem-solving basics
tags: [knowledge, learn, problem-solving, debugging]
personal: false
---
# Problem-solving basics

Most stuck problems are not hard; they are
unexamined. The fix is usually found by stating the
problem precisely, splitting it until one piece can
be tested, and changing one thing at a time — the
same discipline whether the subject is a leaking
tap, a failing program or a plan that keeps
slipping. It pairs with
[deliberate practice and feedback](deliberate-practice-and-feedback-basics.md):
solving is practice with the feedback left in.

## State it before solving it

- **Write the symptom, not the theory.** "It does
  not work" and "the pump is broken" both smuggle in
  conclusions. "No water at the tap since Tuesday,
  tank half full" can be checked.
- **Say what "solved" looks like.** A testable
  finish line — pressure restored, test green,
  deadline met — prevents declaring victory at the
  first change that moves something.
- **List what is known, assumed and unknown.**
  Assumptions are where problems hide; writing them
  down makes them available for testing. This is
  [note-taking](note-taking-and-summarising-basics.md)
  doing diagnostic work.

## Split until a piece can be tested

- **Halve the system.** Test the midpoint: water at
  the tank outlet or not, signal at the halfway
  connector or not. Each test discards half the
  search space, which beats inspecting parts in
  order of suspicion.
- **Reproduce it small.** The smallest case that
  still fails is the one worth studying; everything
  removed without changing the failure was never
  part of the problem.
- **Check the boring causes first.** Power, fuel,
  connections, dates, units, the switch in the
  wrong position. Embarrassing causes are common
  precisely because they are skipped.

## Change one thing, watch the result

- **One change per test.** Two changes and an
  improvement teach nothing about which mattered,
  and the next failure starts from ignorance again.
- **Record every attempt.** Tried-and-failed is
  information; unrecorded, it gets retried. A short
  log with dates turns flailing into a search.
- **Prefer reversible steps.** Where a step cannot
  be undone — cutting, deleting, committing money —
  test on a copy, a spare or a small scale first.
- **When stuck, explain it aloud.** Narrating the
  problem to a person, a page or an empty chair
  forces the skipped step into the open; see
  [teaching and explaining](teaching-and-explaining-basics.md).

## Know when to stop or escalate

- **Timebox the search.** Decide in advance how
  long solo effort is worth; past that, a second
  pair of eyes, a manual or a professional is
  cheaper than another hour.
- **Escalate with the log.** "Tried X, Y, Z; symptom
  unchanged; known A, assumed B" gets help fast.
  "It does not work" restarts the search at zero.
- **Some problems are not yours to solve.**
  Medical, structural, electrical and legal faults
  have qualification boundaries; diagnosing up to
  the boundary is useful, crossing it is not.

## After it is solved

- **Write the cause, not just the cure.** The next
  occurrence is solved in minutes if the record
  says why, and the pattern across records is how
  recurring faults get retired for good.
- **Ask what would have caught it earlier.** A
  checklist line, a gauge, a test — small guards
  added at solve time are the cheapest prevention
  there is.

## See also

- [Learn](README.md) — the shelf this entry sits on
- [Deliberate practice and feedback basics](deliberate-practice-and-feedback-basics.md)
  — feedback as the engine of improvement
- [Reading for understanding basics](reading-for-understanding-basics.md)
  — manuals and sources, read with a purpose
- [Note-taking and summarising basics](note-taking-and-summarising-basics.md)
  — the attempt log and the cause record
