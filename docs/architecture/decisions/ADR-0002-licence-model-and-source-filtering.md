# ADR-0002 — Licence Model and Source Filtering (Non-Commercial)

**Date:** 2026-12-17 · **Status:** Accepted · **Deciders:** owner (@VuDube)

## Context

ProductBrief §25 leaves the licence and commercial intent as owner decisions.
Phase 0 asked; the owner answered:

1. **MIT** for original code.
2. **Non-commercial now** — strict source filtering; exclude
   non-commercial/restricted assets from all imports.

## Decision

1. `LICENSE` = MIT, Copyright (c) 2026 VuDube (APEX-AI-OS).
2. `LICENSE-CONTENT` = CC BY 4.0 for original written content (docs, skill
   instructions, policies); code remains under MIT.
3. Upstream admission rule: content with unknown, restrictive, GPL-derivative
   (into distribution), or non-commercial licences is **not imported** into
   public distribution; concepts may be referenced and independently
   implemented. Every admitted item carries a provenance record first.
4. GPL components (e.g. Agora v2.2+) are compatibility targets only — never
   bundled, modified or redistributed without separate GPL-compliance review.

## Alternatives considered

- Apache-2.0 — viable; MIT chosen for minimal overhead (patent-grant
  difference accepted as inapplicable to current scope).
- Proprietary — rejected: ecosystem goals require permissive reuse.
- CC BY-NC for content — rejected: NC terms would hinder the ecosystem's
  own reuse story while the owner intent is about *inbound* filtering, not
  restricting *outbound* content.

## Consequences

- `sources/upstream-registry.json` marks restricted sources accordingly.
- The marketplace can later add commercial mechanisms only with a separate
  backend/compliance specification (ProductBrief §13.4) — licences here do
  not block that path.

## Verification plan

- CI secret/licence scans; NOTICE.md records third-party attribution duties.
- Provenance records required for any future import (currently zero
  imports; all shipped content is original).
