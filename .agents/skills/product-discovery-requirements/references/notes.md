# Product Discovery and Requirements — Notes and Baseline Template

Worked guidance for the requirements baseline this skill produces.

## Baseline template

```
# Requirements baseline — <product name>

Owner statement (verbatim):
> <the owner's own words, unedited>

## Requirements
R1  <one testable capability>            [settled | provisional | blocked]
    Acceptance: <concrete, checkable state>
R2  ...

## Scope
In:     <capability>  (source: owner statement / answer to Q3)
Out:    <capability>  (why: owner excluded it / contradicts R1)

## Open decisions
D1  <decision> — why it matters: <impact> — owner: <role>
    Provisional default: <what planning assumes meanwhile>

## Status
settled: n  |  provisional: m  |  blocked: k
```

## Question hygiene

- Ask only what changes scope, feasibility or acceptance criteria.
- One batch per session, numbered, each with why it matters.
- Never re-ask a settled decision; the owner statement is the source of
  truth and step 0 has already extracted it.
- Never disguise a default as a question ("we'll use PostgreSQL unless you
  mind?" is a stated default, fine; the baseline must record it as
  provisional default, not as settled).

## Acceptance criteria — good and bad

- Bad: "the app should be fast". Nothing testable, no threshold, no state.
- Good: "the item list renders within 2 seconds on the owner's phone with
  500 items" — observable, measurable, owned device.
- Bad: "user-friendly". Good: "a first-time owner completes the primary
  task unaided in the recorded usability run".

## Contradiction handling — worked example

Owner message: "It must work fully offline, and it must show live prices."
Correct handling: quote both, state the conflict, offer options —
(a) offline-first with last-synced prices clearly labelled, (b) live prices
online-only with cached fallback, (c) live prices require connectivity,
offline read-only. Record the chosen option as a settled decision and the
others in the register. Never pick one silently.

## Provisional baselines — worked example

Owner cannot say whether the product is single-user or multi-tenant.
Correct handling: R-level functionality planned single-user as the
provisional default; D1 records the decision, owner, impact ("multi-tenant
changes storage and identity design"), and the baseline status line shows
provisional: 3. Nobody downstream may treat R4 as settled.
