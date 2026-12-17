# Zero-Mock Policy

**Document ID:** `APEX-CORE-ZEROMOCK-001` · **Version:** 1.0.0

Production paths of APEX-AI-OS MUST NOT contain simulated success. This policy is
release-blocking; it has no exceptions for demo convenience.

## Z1 — Prohibited in production

1. Hardcoded success for a failed or unattempted integration.
2. Fabricated provider responses, model outputs or health statuses.
3. Marking a capability installed when it was only downloaded or copied.
4. Placeholder APKs, dummy release assets, fake checksums.
5. Advertising an MCP server, API or service that does not exist.
6. Claiming an API call occurred when only a prompt was generated.
7. Claiming a test passed when it was skipped, mocked or not run.
8. "Complete" labels over critical execution paths containing TODO/stub behaviour.

## Z2 — Where fixtures are allowed

Inside `quality/tests/fixtures/` and clearly-labelled isolated unit tests. Fixtures
never serve as live integration evidence and never load from production code paths.

## Z3 — Integration honesty

An integration test without its real service available is reported `blocked` with the
exact missing credential/environment — never `passed`, never silently omitted.

## Z4 — Static analysis support

1. `scripts/security/secret_scan.py` flags credential-like strings.
2. `quality/validators/apex_validate.py` flags suspicious placeholder markers
   (`TODO`, `FIXME`, `XXX`, `not implemented`, `mock`, `placeholder`) in canonical
   capability bodies; a flagged production capability fails validation unless the
   marker sits inside an explicitly-scoped, documented exclusion (e.g. this policy
   file).
3. CI runs both gates on every push and PR.

## Z5 — Fixing a violation

Remove the mock; implement the real path or mark the capability `planned`/`blocked`
with the exact dependency. Re-run the full validation suite. Record the correction in
the changelog if it shipped.
