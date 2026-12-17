---
workflow_id: upstream-update-review
version: 1.0.0
trigger: scheduled upstream check detects drift, or an upstream release/commit change is reported
inputs:
  - name: source_id
    required: true
    description: upstream source identifier from sources/upstream-registry.json
prerequisites:
  - source pinned commit recorded
  - access to upstream repository metadata
steps:
  - id: fetch-state
    action: fetch current upstream HEAD and compare to pinned commit
    permission_tier: T0
  - id: diff-impact
    action: assess drift scope (docs/schema/code/licence) against our recorded usage
    permission_tier: T0
  - id: licence-check
    action: re-verify licence files at new HEAD for changes
    permission_tier: T0
  - id: report
    action: open/update tracking issue with drift findings - never silently update pins
    permission_tier: T2
  - id: decision
    action: owner decides re-pin, follow-up audit, or ignore; record decision
    permission_tier: T0
approval_gates:
  - changing a pin or importing upstream changes requires owner-approved review
outputs:
  - drift report issue with pinned-before/after refs
  - updated registry entry after approved re-pin
limits:
  max_tool_calls: 30
  max_retries: 2
  timeout_minutes: 20
  stop_conditions:
    - upstream inaccessible - record last-known state and schedule retry
failure_handling: automation opens issues, never auto-merges; a failed check is reported with timestamps (periodic check, not continuous monitoring)
verification: issue contains exact SHAs; registry diff reviewed in PR
rollback: revert registry commit to previous pin
---

# upstream-update-review

## Overview

Implements ProductBrief §21.1: automation detects drift; humans decide. The
registry (`sources/upstream-registry.json`) is the single source of upstream
truth; nothing imports upstream changes silently.

## Monitoring truthfulness

Scheduled checks are periodic snapshots with recorded timestamps — the
catalogue/site must display last-check time and never imply continuous
uptime monitoring (ProductBrief §21.2).
