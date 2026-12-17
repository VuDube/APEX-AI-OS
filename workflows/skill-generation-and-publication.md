---
workflow_id: skill-generation-and-publication
version: 1.0.0
trigger: a new capability is requested or an existing skill needs re-versioning
inputs:
  - name: capability_request
    required: true
    description: what the skill must do, for which host(s)
  - name: source_evidence
    required: false
    description: references/licences when adapting external material
prerequisites:
  - catalogue searched for duplicates
  - threat model drafted for the capability
steps:
  - id: clarify
    action: capture request; ask only essential unresolved questions
    permission_tier: T0
  - id: dedupe
    action: search catalog/skills.json for duplicates and overlaps
    permission_tier: T0
  - id: references
    action: identify authoritative references and their licences
    permission_tier: T0
  - id: scaffold
    action: generate skeleton via tools/skill-forge/scaffold_new_skill.py
    permission_tier: T2
  - id: author
    action: author SKILL.md contract sections and required resources only
    permission_tier: T2
  - id: evals
    action: write positive/negative/boundary/failure eval cases to quality/evals/
    permission_tier: T1
  - id: validate
    action: run apex_validate.py and skill-validation-provenance review; record evidence
    permission_tier: T1
  - id: adapters
    action: compile adapter bundles for declared targets; verify hashes
    permission_tier: T1
  - id: review
    action: independent review (code-quality-reviewer) with report and proposed version
    permission_tier: T0
  - id: publish
    action: after owner approval - merge, regenerate catalogue via CI, tag version
    permission_tier: T2
approval_gates:
  - publish requires owner approval and green validation CI
outputs:
  - schema-valid skill with provenance and eval manifest
  - adapter bundles (CI artifacts)
  - updated generated catalogue
limits:
  max_tool_calls: 100
  max_retries: 3
  timeout_minutes: 60
  stop_conditions:
    - duplicate capability found without documented merge/decomposition plan
    - licence incompatible with non-commercial distribution (ADR-0002)
    - validation irrecoverably failing
failure_handling: park as planned/blocked with reasons; never publish partial capability content
verification: validator exit 0; eval manifest present; review recorded; catalogue regenerated deterministically
rollback: revert merge commit; CI regenerates catalogue; published bundles revoked per incident procedure if distributed
---

# skill-generation-and-publication

## Overview

The Skill Forge pipeline (ProductBrief §7.4) as an executable procedure.
Stages map 1:1 to `tools/skill-forge/README.md`; this workflow adds the
gates, bounds and approval points.

## Honesty requirements

- Evals written here are **definitions**; executed eval runs (when an LLM
  host is available) record model, version, date and per-case results — a
  definition is never reported as a result.
- Adapted content cannot enter publication without a provenance record and a
  licence compatible with the non-commercial filter.
