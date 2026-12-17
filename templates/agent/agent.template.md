---
agent_id: {{AGENT_ID}}
version: 0.1.0
role: {{ROLE_TITLE}}
mission: "{{MISSION_ONE_LINE}}"
responsibilities:
  - "{{RESPONSIBILITY_1}}"
exclusions:
  - "{{EXCLUSION_1}}"
inputs: "{{INPUTS_DESCRIPTION}}"
outputs: "{{OUTPUTS_DESCRIPTION}}"
allowed_skills: []
allowed_tools: []
permission_tier:
  max: {{MAX_TIER}}
approval_requirements:
  - "{{APPROVAL_NOTE}}"
delegation: "{{DELEGATION_NOTE}}"
failure_escalation: "{{ESCALATION_NOTE}}"
verification: "{{VERIFICATION_NOTE}}"
supported_hosts:
  - agent-skills-spec-hosts
model_preferences: []
---

# {{ROLE_TITLE}} — Agent Contract

## Mission

Full mission statement: what this role exists to do and what outcome the
ecosystem expects from it.

## Responsibilities

Concrete, checkable duty list.

## Explicit exclusions

What this role must refuse or route elsewhere — exclusions are contractual,
not advisory.

## Input / output contract

Accepted inputs, produced outputs, and their formats.

## Permission ceiling

Maximum tier and what that permits; anything above requires the approval
policy (`core/approval-policy.md`).

## Delegation and handoff

Structured handoff payload: task id, scope, constraints, expected evidence.
The receiver re-checks scope; delegated results are untrusted until verified.

## Failure and escalation

What counts as blocked, and the exact escalation path (which role/owner, with
what information).

## Verification procedure

How this role's output is independently checked before it is trusted.
