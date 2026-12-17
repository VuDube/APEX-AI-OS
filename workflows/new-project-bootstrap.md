---
workflow_id: new-project-bootstrap
version: 1.0.0
trigger: owner requests a new project, app or capability be initialised from a requirements baseline
inputs:
  - name: requirements_baseline
    required: true
    description: settled requirements with REQ-IDs and acceptance criteria
  - name: target_environment
    required: true
    description: repository path or new-repo parameters, host/platform target
prerequisites:
  - requirements baseline confirmed by owner (no unresolved blocking decisions)
  - public/private boundary classification decided for all artifacts
steps:
  - id: classify
    action: classify every artifact public/private per core/security-policy.md; record classification
    permission_tier: T0
  - id: scaffold
    action: create repository skeleton per ProductBrief section 17 structure rules (no placeholder files)
    permission_tier: T2
  - id: policies
    action: attach governing policies (constitution, AGENTS.md) and boundary declarations
    permission_tier: T2
  - id: plan
    action: produce implementation plan via software-implementation-planning
    permission_tier: T0
  - id: ci
    action: add minimal validation CI (validate + test) before any production-path code
    permission_tier: T2
  - id: first-increment
    action: implement first verified increment with tests; record evidence
    permission_tier: T2
approval_gates:
  - repository creation and initial push (owner approval)
outputs:
  - initialised repository with policies and CI
  - implementation plan committed
  - first increment merged with validation evidence
limits:
  max_tool_calls: 120
  max_retries: 3
  timeout_minutes: 90
  stop_conditions:
    - any blocking open decision discovered during classification
    - secret or private-data material detected in planned public paths
failure_handling: halt on unresolved decisions; report exact blockers; never scaffold around a blocker with placeholder content
verification: validators pass on the new tree; CI green on the first push; plan REQ coverage matrix complete
rollback: delete the freshly created repository/branch (owner-approved destructive action) or revert the bootstrap commit
---

# new-project-bootstrap

## Overview

Turns a settled requirements baseline into a governed repository: boundary
classification first, skeleton second, plan third, CI before production code,
and a first verified increment that proves the pipeline end to end.

## Procedure detail

1. **classify** — walk the baseline's artifacts and decide public/private per
   artifact; anything uncertain is private until reviewed (fail closed).
2. **scaffold** — create only directories with defined owners and real
   content pending; no empty-dir theatre (ProductBrief §17.1 note).
3. **policies** — AGENTS.md/core policies and the boundary declarations are
   committed before implementation begins.
4. **plan** — the implementation plan becomes the execution contract.
5. **ci** — validate+test workflows exist and run before production paths.
6. **first-increment** — one task from the plan, fully verified, proving
   validator + CI + evidence chain works.

## Verification and acceptance

Bootstrap is complete when: validators exit 0 on the new tree; CI is green on
`main`; the plan's coverage matrix maps every REQ; the report lists all
classifications made.
