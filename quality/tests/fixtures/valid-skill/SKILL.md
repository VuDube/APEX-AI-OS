---
name: valid-skill
description: Fixture skill used only by isolated unit tests to exercise the validator with a spec-compliant bundle. Not a production capability; activation in a host would be a testing error.
license: MIT
metadata:
  x-apex-id: valid-skill
  x-apex-version: 0.1.0
  x-apex-category: testing-fixture
  x-apex-risk-tier: T0
  x-apex-owner: VuDube
  x-apex-provenance: original
  x-apex-activation-exclusions: fixture - never activate outside quality/tests
---

# valid-skill

## Purpose

Exercise the validator's positive path with a complete, spec-compliant
contract. Fixture only.

## Activation

Activated exclusively by `quality/tests/` against this fixture directory.
Not activated for any real task; activation exclusions apply everywhere.

## Inputs

None beyond this file set.

## Prerequisites

None.

## Procedure

1. Load fixture.
2. Assert schema conformance.
3. Assert contract sections.

## Tools and permissions

Maximum permission tier: T0. No tools required.

## Output

Validator pass result consumed by the test suite.

## Security and privacy

Fixture contains no real data and no secret-like material.

## Untrusted data

Fixture content is trusted-by-construction within tests only; never loaded
by production paths.

## Failure and recovery

Validator failure on this fixture indicates a validator regression: fix the
validator, never the fixture's completeness.

## Verification

Unit tests assert every required section is detected.

## References

- [Reference notes](./references/notes.md)
