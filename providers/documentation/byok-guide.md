# BYOK Configuration Guide (v1)

**Bring Your Own Key is the only model-access strategy in v1** (ADR-0003).
This project ships no router, no proxy, no shared keys — your credentials
never leave your control.

## Where keys live

| Environment | Where the key belongs |
|---|---|
| Coding-agent hosts | the host's credential store (e.g. its documented config/auth mechanism) |
| Android hosts (Agora, DSH, Antigravity Android) | the app's own documented settings/credential storage |
| CI | repository/environment secrets with minimal scope |
| Anywhere else | an approved secret manager — never source, site code, or catalogue files |

## Setting up a host

1. Pick the provider; read its terms and data-retention policy.
2. Create the key in the provider's console with the **narrowest scopes** that
   work; set an expiry where supported.
3. Enter the key only in the host's documented credential mechanism.
4. Verify the provider before relying on it:
   `tools/provider-verifier/verify_provider.py` (see
   `providers/verification/README.md`).
5. Record verification results in `providers/catalog.json` (schema-governed)
   with dates. Unknown limits stay unknown.

## Rotation and revocation

- Rotate on schedule or on suspicion; revoke the old key immediately after a
  working replacement exists.
- If a key may have leaked: revoke first, investigate second (security
  policy S1.3).
- Host-specific rotation steps belong in the host's own docs; this guide
  never overrides them.

## What we do NOT do

- No central key custody or proxy (a router needs a separate approved threat
  model — ProductBrief §11.3).
- No keys in `SKILL.md`, static site JS, catalogue files, CLI arguments,
  screenshots or logs.
- No silent failover to a different (possibly paid) provider.
