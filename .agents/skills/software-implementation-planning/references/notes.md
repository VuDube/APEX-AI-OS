# Software Implementation Planning — Notes and Plan Template

Worked guidance for the implementation plan this skill produces.

## Plan template

```
# Implementation plan — <feature> (baseline: <baseline ref>)
Requirements status carried in: settled n | provisional m | parked k

## Tasks (dependency order)
T1  implements R1, R2            depends on: none
    write-set: src/approval/gate.py (new), quality/tests/test_gate.py (new)
    does: <one coherent increment>
    verify: python3 -m pytest quality/tests/test_gate.py -> 4 pass
    risks: none
T2  implements R3                depends on: T1
    write-set: ...
    approval gate: new dependency `foobar` -> requires owner approval
    ...

## Risk register
T2 | migration lock | validator error code X | migrate before task, test both paths

## Approval checkpoints
T2 dependency add  | owner        | blocks T2 until granted
T5 vault reference | owner        | never writes secret values

## Non-goals
- refactoring src/legacy/ (untouched)
- changing build-catalog CI wiring (untouched)

## Completeness
covered: R1(T1) R2(T1) R3(T2) ...   parked: R5 (D1 owner: <role>)
assumptions: none | UNGROUNDED list (repository walk pending)
```

## Task sizing

One task = one coherent increment a reviewer could verify in isolation:
a module plus its tests, a schema plus its validator support, a workflow
plus its dry-run evidence. A task whose verification step is "run the
whole suite" is too big; a task with no verification step is not a task.

## Write-set discipline — worked example

T1 and T2 both need `catalog/build-manifest.json`. Wrong: both list it.
Right: T1 introduces the content change and owns the file; T2 consumes it
read-only (its write-set names its own new files only). If both must
write, merge into one task. The plan shows file ownership per stage —
the implementer should never discover an overlap at execution time.

## Parking — worked example

R5 needs the owner's hosting decision (open decision D1). Correct: T7
parked, listed under Completeness as `parked: R5 (D1 owner: product
owner)`, with the unblocking condition ("plan revision when D1 settles").
Wrong: silently dropping R5 from the plan, or planning around an invented
answer and recording the invented answer as settled.

## UNGROUNDED plans — worked example

The repository checkout is unavailable mid-planning. Correct: the plan is
emitted with a dedicated assumptions section — "existing validator supports
--json (assumed, unverified)" — the grounding step marked pending, and the
status line UNGROUNDED. Handing an UNGROUNDED plan to an implementer
violates the execution policy; the plan may be discussed, not executed.

## Interface between plan and implementation

The plan is the contract: the engineer role (see
`agents/roles/software-engineer.md`) executes tasks within write-sets and
returns deviations to re-planning. Any fact the plan got wrong (path,
interface, existing behaviour) is a plan defect to record — implementation
adjusts only via re-planning, never by improvising inside the task.
