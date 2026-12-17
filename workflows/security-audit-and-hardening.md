---
workflow_id: security-audit-and-hardening
version: 1.0.0
trigger: scheduled security review, security-sensitive change landed, or audit request
inputs:
  - name: audit_scope
    required: true
    description: paths/components to review (default whole-repo canonical surfaces)
prerequisites:
  - secret scanner available
  - current OWASP LLM/agentic guidance reference noted with access date
steps:
  - id: secrets
    action: run scripts/security/secret_scan.py; triage findings
    permission_tier: T1
  - id: workflows
    action: audit GitHub Actions: pinning, permissions, input handling, fork exposure
    permission_tier: T1
  - id: boundaries
    action: verify no vault/private markers or secret patterns in public paths
    permission_tier: T1
  - id: untrusted-input
    action: review trust boundaries in skills/tools (injection, traversal, unsafe execution)
    permission_tier: T1
  - id: dependencies
    action: dependency and licence audit on changed manifests
    permission_tier: T1
  - id: remediate
    action: file findings with severity; apply hardening fixes with tests
    permission_tier: T2
  - id: verify-fixes
    action: re-run scans and tests; record evidence
    permission_tier: T1
approval_gates:
  - credential revocation or public advisory requires immediate owner involvement
outputs:
  - security review report with findings, severities, evidence
  - remediation commits with re-scan evidence
limits:
  max_tool_calls: 100
  max_retries: 2
  timeout_minutes: 60
  stop_conditions:
    - active exposure suspected - switch to incident response (S6) immediately
failure_handling: findings never auto-dismissed; uninterpretable results are medium-severity findings requiring human triage
verification: re-scan clean (or findings explicitly waived by owner with expiry); tests green
rollback: revert hardening commits individually; re-run scans after revert
---

# security-audit-and-hardening

## Overview

Executes the required gates of ProductBrief §19.1 items 3-7 as a repeatable
procedure, and prepares for §21.3 incident response. The audit's default
scope covers: canonical capability surfaces, tools, workflows (CI), site
JavaScript, and any newly changed paths.

## Findings policy

Every finding: ID, severity, evidence, remediation or waiver (owner-approved,
with expiry). Waivers are recorded in the report — silence is not a waiver.
