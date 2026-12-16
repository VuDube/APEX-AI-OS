# Operating Principles — APEX-AI-OS

**Document ID:** `APEX-CORE-PRINCIPLES-001` · **Version:** 1.0.0

The fifteen invariants from `ProductBrief.md` §2, restated as daily operating rules
with concrete acceptance interpretations.

1. **Evidence over assertion.** A completion claim without an observable artifact is
   defect, not style. Acceptance: every "done" in a report links to file, command,
   test or release evidence.
2. **No false completion.** Acceptance: reports use the status vocabulary verbatim;
   "tested" appears only with a recorded run.
3. **Zero mock production behaviour.** Acceptance: grep gates in CI (secret scan +
   validator placeholder checks) fail on suspicious stubs in production paths.
4. **Tests may use fixtures.** Acceptance: fixtures live only under
   `quality/tests/fixtures/` and carry a `_fixtures` marker in their metadata.
5. **Least privilege.** Acceptance: each agent/workflow declares a permission ceiling
   from [`capability-tiers.md`](./capability-tiers.md); CI validates declarations.
6. **Human approval for consequential actions.** Acceptance: approval gates are named
   inside workflows (`approval_gates:`) and checked before the consequential step.
7. **Source integrity.** Acceptance: no content ships without a provenance record when
   it did not originate here; `sources/provenance/` is the register.
8. **Progressive disclosure.** Acceptance: skill bodies stay within the Agent Skills
   size guidance; heavy material lives in `references/` loaded on demand.
9. **Platform honesty.** Acceptance: compatibility values only change through recorded
   host tests; the catalogue exposes per-host status, never a global blanket badge.
10. **Mobile-first, cloud-assisted.** Acceptance: no marketplace feature requires
    terminal, Docker, root or local LLM; heavy work routes to CI by design table in
    `ProductBrief.md` §5.4.
11. **No hidden paid dependency.** Acceptance: any new external service lands with a
    cost/quota disclosure section before use is permitted.
12. **Reproducible delivery.** Acceptance: `build-catalog.yml` fails on non-identical
    regeneration; pins recorded in `VERSIONS.md`.
13. **Fail closed.** Acceptance: validators exit non-zero on schema/contract violations;
    release steps verify prerequisites before acting.
14. **Surgical changes.** Acceptance: PRs list their affected paths and contain no
    unrelated modifications; reviewers check diffs against the stated scope.
15. **Data minimisation.** Acceptance: no personal data in fixtures, logs or issues;
    the privacy policy governs third-party uploads.

## Precedence

When principles collide, lower numbers win within the same layer, except that safety
(Article 3 of the constitution) outranks everything inside Layer 1. Conflicts between
layers resolve upward (Layer 0 first) — see [`context-management.md`](./context-management.md).
