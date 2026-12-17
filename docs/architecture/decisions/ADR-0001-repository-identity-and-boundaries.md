# ADR-0001 — Repository Identity, Visibility and Public/Private Boundary

**Date:** 2026-12-17 · **Status:** Accepted · **Deciders:** owner (@VuDube)

## Context

Phase 0 requires establishing the GitHub identity and the boundary between
the public ecosystem and confidential material. Evidence gathered:

- Owner account: `VuDube` (authenticated session confirmed).
- `VuDube/APEX-AI-OS` — public repository, branch `main`, commit
  `6e52fe1d75596a5f9757729a4e0768eb86f2e4c1` containing AGENTS.md and
  ProductBrief.md, byte-identical (SHA-256) to the owner's uploaded
  authoritative versions.
- `VuDube/APEX-AI-OS-VAULT` — repository exists and is empty (no commits;
  API returns 409 "Git Repository is empty"). Owner asserts it is private;
  privacy assertion to be re-verified in Settings by the owner since the
  automation cannot change or fully verify visibility.

## Decision

1. `APEX-AI-OS` is the authoritative public repository; `APEX-AI-OS-VAULT`
   is the private companion and MUST be private. Owner to verify: Settings →
   General → Danger Zone → Change repository visibility.
2. Vault→public transfer is allowlist-based and reviewed
   (`core/security-policy.md` S2); never a mirror. CI fails public outputs
   containing vault markers or secret patterns.
3. Public repo consumes nothing from the vault; the vault consumes public
   releases via pinned refs only.

## Alternatives considered

- Single public repo with private paths — rejected (no real privacy).
- Separate org — rejected (owner operates personally; can migrate later).
- Vault as gist/private repo per-project — rejected (fragmented audit).

## Consequences

- Vault bootstrap must create content proving the boundary (signing
  reference-only files, credential rules).
- Any visibility drift is a security incident (S6).

## Verification plan

- Public: anonymous access to repo (observed: HTTP 200).
- Vault: owner confirms "Private" badge; automation records the assertion
  and flags verification as a required owner action.
