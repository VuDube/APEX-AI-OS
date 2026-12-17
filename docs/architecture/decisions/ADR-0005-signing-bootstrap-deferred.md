# ADR-0005 — Signing Bootstrap Prepared; Execution Deferred Pending Authorisation

**Date:** 2026-12-17 · **Status:** Accepted (execution blocked) · **Deciders:** owner (@VuDube)

## Context

ProductBrief §15.5/§15.6 and AGENTS.md §10.3 require a persistent per-app
signing identity provisioned once via an authorised bootstrap: the normal
`GITHUB_TOKEN` cannot write repository secrets; a short-lived, narrowly
scoped credential with Actions-secrets write (or a GitHub App) is required,
used in a protected environment and revoked after use. The owner chose:
**prepare everything now; execute later with authorisation**.

## Decision

1. The vault ships `.github/workflows/signing-bootstrap.yml` — a
   `workflow_dispatch`-only, environment-protected workflow that generates
   the keystore (keytool), validates parameters, and provisions protected
   secrets via the REST API using a caller-supplied bootstrap credential
   (`BOOTSTRAP_TOKEN` secret), then prints revocation instructions. It
   performs **no** key material commits, logs or artifact exports of
   unencrypted key data.
2. `signing/` in the vault holds references only: `key-inventory.json`
   (empty at bootstrap) and `recovery-procedure.md` (documented; recovery
   claims remain unverified until a restore test runs).
3. No signing execution occurs in this phase. Any APK release remains
   blocked until: owner authorises, bootstrap runs, inventory records the
   fingerprint, and a recovery drill is executed and documented.

## Alternatives considered

- Authorise during this session via PAT — rejected by owner choice; PAT
  handling by the owner in-chat is an avoidable exposure path.
- Play App Signing enrolment as primary — deferred; requires Play
  developer account decisions outside current scope.

## Consequences

- `workflows/android-app-factory.md` sign/publish gates stay blocked.
- `signing-bootstrap.yml` fails closed without the protected environment and
  `BOOTSTRAP_TOKEN`; it never invents fallbacks.

## Verification plan

Post-bootstrap checklist (recorded in vault `audit-records/`): fingerprint
recorded in inventory; secret readable only in protected environment;
bootstrap credential revoked (owner confirms); restore drill scheduled.
