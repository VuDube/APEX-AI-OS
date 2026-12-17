---
name: invalid-skill
description: Fixture skill deliberately violating naming, metadata and section rules for negative-path validator tests. Not a production capability and must always fail validation.
license: MIT
metadata:
  x-apex-id: invalid-skill
  x-apex-custom-key: not-permitted
  x-apex-provenance: bogus-provenance-value
---

# invalid-skill

## Purpose

A negative fixture: missing required sections, mismatched name rules and
forbidden metadata keys must all be caught.

## Activation

Never to be activated; it exists to fail validation in tests only.
