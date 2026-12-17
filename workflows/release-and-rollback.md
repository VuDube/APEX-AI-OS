---
workflow_id: release-and-rollback
version: 1.0.0
trigger: a release candidate is ready and publication is requested
inputs:
  - name: release_candidate
    required: true
    description: version, artifacts and evidence bundle staged for release
  - name: approval_ref
    required: true
    description: owner approval record (issue/PR comment or environment rule)
prerequisites:
  - all mandatory release checklist gates pass with evidence (AGENTS.md section 16)
  - changelog and release notes accurate
  - rollback steps documented and tested where claimed
steps:
  - id: gate-check
    action: verify every mandatory gate evidence row exists and passes
    permission_tier: T1
  - id: checksums
    action: generate/verify SHA-256 sums and provenance metadata
    permission_tier: T1
  - id: publish
    action: publish through protected workflow with approval record referenced
    permission_tier: T4
  - id: post-verify
    action: re-fetch published assets; verify checksums match; record release evidence
    permission_tier: T1
  - id: announce
    action: update documentation links/status; record release ID in register
    permission_tier: T2
approval_gates:
  - publish step requires the approval record to exist BEFORE execution
outputs:
  - published release with direct assets and checksums
  - release record with gate evidence and rollback path
limits:
  max_tool_calls: 60
  max_retries: 2
  timeout_minutes: 45
  stop_conditions:
    - any gate evidence missing or failing
    - approval record absent or stale (scope mismatch)
failure_handling: abort publication; report failed gates; no partial publishing
verification: post-verify confirms retrievability and checksum equality; release record stores IDs and URLs
rollback: delete/correct the release (owner-approved destructive action); restore previous tagged state; document the incident
---

# release-and-rollback

## Overview

The publication gate for every distributable artifact. Implements AGENTS.md
§16 as a hard sequence; the approval record is verified **before** publish,
not remembered afterwards.

## Rollback honesty

Rollback steps are tested where the platform permits (staging → delete/
re-publish drill); where a drill has not run, the release record states
"rollback documented, not yet drilled" — never "rollback verified".
