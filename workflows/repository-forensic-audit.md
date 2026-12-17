---
workflow_id: repository-forensic-audit
version: 1.0.0
trigger: repository or upstream source needs evidence-based inspection before use, import or trust decisions
inputs:
  - name: repository_ref
    required: true
    description: URL or path plus optional pinned ref to audit
  - name: audit_questions
    required: false
    description: specific claims or risks to check
prerequisites:
  - read access to the target repository
  - secret-scanner available for exposure checks
steps:
  - id: pin
    action: record URL, branch, full HEAD commit SHA, access date and method
    permission_tier: T0
  - id: inventory
    action: tree inventory with binaries and bundled content flagged
    permission_tier: T0
  - id: licences
    action: read licence files and manifests; record SPDX with evidence paths
    permission_tier: T0
  - id: executable-surface
    action: enumerate scripts/hooks/workflows/installers; analyse destinations and permissions
    permission_tier: T0
  - id: secrets-scan
    action: run credential-pattern scan; report redacted findings
    permission_tier: T1
  - id: findings
    action: compile findings register with severity and evidence per finding
    permission_tier: T0
  - id: recommendation
    action: issue adopt/adapt/reference/quarantine/exclude recommendation per component
    permission_tier: T0
approval_gates: []
outputs:
  - audit report with pinned identity and per-finding evidence
  - upstream registry entry (sources/upstream-registry.json) when external
limits:
  max_tool_calls: 80
  max_retries: 2
  timeout_minutes: 60
  stop_conditions:
    - repository inaccessible after documented attempts
    - file budget exceeded without viable sampling plan
failure_handling: report blocked with exact access gaps; never summarise from memory or secondary sources
verification: every finding cites path:line or command output; licence rows cite observed files
rollback: not applicable (read-only workflow)
---

# repository-forensic-audit

## Overview

The admission gate for external code and the grounding step for unfamiliar
repositories. Implements AGENTS.md §1.3 as an executable procedure using the
`repository-forensic-audit` skill.

## Evidence discipline

Nothing enters the registry on README authority: licences are read from
files, commits are pinned, executable surfaces are enumerated from the tree.
PDF-era claims about a source are recorded as unverified until this workflow
runs against the live repository.

## Integration with sources/

Audits of external sources append/refresh entries in
`sources/upstream-registry.json` and, where import is proposed, open a
provenance record under `sources/provenance/` — imports themselves remain
blocked until the licence audit passes the non-commercial filter (ADR-0002).
