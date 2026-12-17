# ADR-0003 — BYOK-Only Model Access in v1 (No Provider Router)

**Date:** 2026-12-17 · **Status:** Accepted · **Deciders:** owner (@VuDube)

## Context

ProductBrief §25 (decision 8) asks whether a provider router is required for
v1 or whether BYOK per host suffices; §11.2/§11.3 define heavy obligations
for any router (auth, quotas, abuse controls, key isolation, audit, separate
threat model). The owner chose **BYOK-only**.

## Decision

1. v1 ships: provider record schema, admission/verification procedure,
   verifier tool, BYOK configuration guide. No router, no proxy, no central
   key custody.
2. `providers/catalog.json` ships with zero entries — admission requires
   human verification via `tools/provider-verifier/verify_provider.py` with
   the owner's own key; unknown values stay unknown.
3. Routing remains a future ADR with the full control set; nothing in the
   foundation presumes it.

## Alternatives considered

- Router scaffold in v1 — rejected: unauthenticated routing code invites
  misuse; obligations (§11.2) would be unmet scaffolding pretending to be a
  feature; zero-mock policy forbids advertising it as usable.
- Hardcoded "free provider" defaults — rejected: free-tier volatility; no
  time-stamped claims exist yet.

## Consequences

- Cross-host key setup is manual per host (documented in
  `providers/documentation/byok-guide.md`).
- No retry/failover logic across providers exists in project code; hosts'
  own behaviours govern.

## Verification plan

- Schema validation of provider records in CI.
- When the first provider is admitted: recorded probe evidence with date.
