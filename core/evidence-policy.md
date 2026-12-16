# Evidence Policy

**Document ID:** `APEX-CORE-EVIDENCE-001` · **Version:** 1.0.0

## V1 — Status vocabulary (canonical)

| Status | Meaning | Minimum evidence |
|---|---|---|
| `not_started` | no work begun | — |
| `planned` | specified, not built | spec/ADR link |
| `in_progress` | actively being built | current diff/branch |
| `blocked` | cannot proceed | exact missing permission/decision/dependency/environment |
| `failed` | attempted, did not succeed | error output |
| `implemented_unverified` | working code exists by author's account; not validated | file paths; author's tests if any |
| `schema_validated` | passed schema/contract validation | validator command + exit 0 + date + commit |
| `integration_tested` | exercised against the real host/service | recorded run: date, versions, output |
| `device_tested` | exercised on the named physical device | recorded run incl. device identifiers |
| `verified` | independently re-checked result | second-run evidence or distinct reviewer |
| `released` | published and retrievable | release ID/URL |
| `installed` | a host reports the capability installed | host-side confirmation |
| `deprecated` | superseded; still present | successor pointer + date |
| `unsupported` | declared out of support | reason + date |

Status may only move upward with the evidence in the table. Skipping evidence classes
is prohibited; `implemented_unverified` is an honest parking state, not a failure.

## V2 — Claim structure

Every material completion claim states: requested outcome; actions actually performed;
files/resources changed; tools/services actually invoked; tests with exact results
(pass/fail/blocked/skipped, command, version, date, commit); unresolved issues;
release identifiers if any; what was **not** verified.

## V3 — Evidence storage

1. Test evidence: command, tool version, date/time (UTC), commit, environment,
   host/device versions where relevant, redacted logs, artifact checksums, known
   limitations — recorded under `quality/reports/` or the release record.
2. No sensitive personal data in evidence. Logs are redacted of tokens/keys/paths the
   owner marks private before committing.
3. Host integration evidence records the pinned host version; device evidence records
   the exact device model and OS build.

## V4 — Evaluation evidence (LLM evals)

1. Every recorded eval run states: model, model version, prompt/manifest hash, run
   date, per-case result. LLM evals are probabilistic: a single pass proves nothing
   universal; manifest-driven batches are the unit of evidence.
2. Eval definitions with no execution yet are published with status
   `defined_not_executed` — visible and honest, never disguised as results.

## V5 — Anti-patterns (release-blocking)

- "It should work" phrased as "it works".
- A green checkmark inferred from a skipped job.
- A number with no measurement behind it (device budgets from the legacy PDF remain
  hypotheses until measured).
- Provider "free forever" claims, quota numbers without source+date.
- Treating download completion as installation; catalogue presence as execution proof.
