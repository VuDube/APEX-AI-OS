---
workflow_id: {{WORKFLOW_ID}}
version: 0.1.0
trigger: "{{TRIGGER_DESCRIPTION}}"
inputs:
  - name: {{INPUT_NAME}}
    required: true
    description: "{{INPUT_DESCRIPTION}}"
prerequisites:
  - "{{PREREQUISITE_1}}"
steps:
  - id: step-1
    action: "{{ACTION_DESCRIPTION}}"
    permission_tier: T0
approval_gates: []
outputs:
  - "{{OUTPUT_1}}"
limits:
  max_tool_calls: 50
  max_retries: 3
  timeout_minutes: 30
  stop_conditions:
    - "{{STOP_CONDITION_1}}"
failure_handling: "{{FAILURE_NOTE}}"
verification: "{{VERIFICATION_NOTE}}"
rollback: "{{ROLLBACK_NOTE}}"
---

# {{WORKFLOW_ID}}

## Overview

What this workflow accomplishes and when it is the right tool.

## Procedure detail

Expand each frontmatter step with concrete instructions, branching, and the
evidence each step must produce before the next begins.

## Approval gates

Where human approval is required and what the approver sees.

## Failure paths

Bounded failure handling: retry policy, stop conditions, terminal states.

## Verification and acceptance

Objective checks that prove the workflow's contracted outcome, and the
evidence to retain.
