# Privacy Policy — APEX-AI-OS

**Document ID:** `APEX-CORE-PRIVACY-001` · **Version:** 1.0.0

## P1 — Data minimisation

The project collects nothing by design. The static site runs no analytics, sets no
cookies, and makes no third-party requests. Catalogue downloads are plain static
files; no telemetry is attached to them. If analytics are ever proposed, they require
an ADR with a lawful basis, retention limit and owner approval.

## P2 — Personal data rules

1. No real personal data in fixtures, examples, logs, issues or test evidence. Fixtures
   use synthetic names/data.
2. Issue and PR text is public; reporters redact private paths, emails and identifiers
   before filing. Maintainers redact on sight when someone forgets.
3. Evidence reports store device identifiers only at the granularity needed for
   compatibility claims (model/OS build), never serial numbers or owner-identifying
   data.

## P3 — Third-party uploads

Private source, confidential documents, personal data and private prompts are not
uploaded to external services (including model providers) without a justified purpose
and owner authorisation. BYOK usage sends exactly the data the user chose to send to
the provider the user chose; APEX adds no hidden hop. Provider data-retention and
training-policy links are recorded per provider before any recommendation is made.

## P4 — Repository boundary as privacy control

The vault (`APEX-AI-OS-VAULT`) is private. Vault→public transfer is allowlist-based,
reviewed and secret-scanned (ADR-0001). Accidental exposure is handled as a security
incident: revoke/scrub first, diagnose second, document third.

## P5 — Retention

1. CI artifacts: retained ≤ 14 days (build bundles, scan reports).
2. Evidence reports: retained with the release they justify; superseded reports are
   kept for audit trail with a `superseded_by` pointer.
3. No personal-data store exists anywhere in this project; hence no deletion workflow
   is needed. If one ever becomes necessary, an ADR precedes the store.

## P6 — User-facing commitments

Users installing capabilities are told exactly what a capability reads/writes before
activation (marketplace "Review" step). A capability that cannot state its data access
in plain language is not published.
