# Execution Policy

**Document ID:** `APEX-CORE-EXECUTION-001` · **Version:** 1.0.0

How work is planned, executed, bounded and terminated inside APEX-AI-OS.

## E1 — Task lifecycle

Every substantial task passes: scope restatement → inspection → dependency-aware plan
→ implementation in verified increments → continuous validation → security/licence
review → diff review → acceptance tests → delivery report (AGENTS.md §14, §17). Tasks
skip steps only when the report states which step was skipped and why.

## E2 — Bounded autonomy

1. Loops have hard limits before they start: maximum iterations, tool calls, wall-clock
   time and token/cost budget. Defaults: 25 tool calls/task, 30 min wall-clock, budget
   as approved. Exceeding any limit halts with a `blocked` report, not a stretch.
2. "Keep working until done" is not an execution policy. Terminal states are: outcome
   achieved with evidence; blocker identified (with the exact missing decision,
   permission, credential or environment); failure with diagnosis.
3. Retries: bounded (default ≤3), exponential backoff for retryable transport errors,
   never for non-idempotent actions without a fresh approval.

## E3 — Parallelism and write safety

1. Parallel tasks are declared with their write sets; two tasks never write the same
   path. Shared canonical files (catalogue outputs) are written only by their owning
   generator.
2. Delegation happens only where the host demonstrably supports it; delegated output is
   untrusted until re-verified by the orchestrator.

## E4 — Checkpoints and state

Task state persists only through repository content (files, issues, PRs) — never in
ephemeral memory treated as durable. Long tasks checkpoint at coherent increments so
any interrupted run resumes from recorded state.

## E5 — Environment and placement

Workloads execute where the placement table (`ProductBrief.md` §5.4) sends them:
light tasks on-device, finite heavy jobs in GitHub Actions, persistent services on a
separately approved runtime. GitHub Actions is a finite runner, Pages is static
hosting; neither is a backend, and neither pretends to be.

## E6 — Failure handling

1. On validator or test failure: fix the generator/source, re-run everything affected;
   never patch generated output by hand, never widen a test to make it pass.
2. On external-service failure: record exact error, mark dependent tests `blocked`,
   continue with independent work.
3. On ambiguity that risks user data, cost, security or scope: stop, ask one concise
   specific question, proceed with independent work meanwhile.

## E7 — Change hygiene

1. Inspect before edit; preserve unrelated work; no drive-by refactors.
2. Generated files are regenerated, never hand-edited; CI enforces byte reproducibility.
3. Every substantive change updates the requirements register rows it touches
   (`quality/requirements/register.json`).
