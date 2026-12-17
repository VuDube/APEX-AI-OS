---
workflow_id: android-app-factory
version: 1.0.0
trigger: an approved app manifest exists and a release build is requested
inputs:
  - name: app_manifest
    required: true
    description: schema-valid app manifest (quality/schemas/app-manifest.schema.json)
  - name: release_notes
    required: true
    description: drafted release notes for the target version
prerequisites:
  - persistent signing identity provisioned (ADR-0005 bootstrap executed) or build explicitly unsigned-for-testing
  - toolchain pins resolved (AGP/Gradle/Kotlin/NDK recorded in VERSIONS.md)
  - source tree tests pass locally
steps:
  - id: validate-manifest
    action: validate app manifest against schema; check version code monotonicity
    permission_tier: T0
  - id: resolve-deps
    action: resolve pinned dependencies; verify lock state
    permission_tier: T0
  - id: test
    action: run unit and integration tests plus static checks
    permission_tier: T1
  - id: build-release
    action: build release variant only; capture build provenance
    permission_tier: T3
  - id: verify-build
    action: verify package id, label, version, debuggable=false, ABI packaging, 16 KB alignment where native libs exist
    permission_tier: T1
  - id: sign
    action: align and sign with the persistent app identity; verify signature and fingerprint
    permission_tier: T4
  - id: package-evidence
    action: generate SHA-256 sums, SBOM and provenance where supported
    permission_tier: T1
  - id: smoke-test
    action: install and smoke-test on emulator/device farm where available; record results
    permission_tier: T3
  - id: publish
    action: publish direct APK release asset with notes and checksums after owner approval
    permission_tier: T4
  - id: device-test
    action: record physical install/upgrade on Redmi 15C before any device-tested claim
    permission_tier: T4
approval_gates:
  - sign step requires signing bootstrap completion record (ADR-0005)
  - publish step requires owner approval (Publishing class)
outputs:
  - signed release APK with SHA256SUMS, notes, fingerprint record
  - verification report per android-release-verification skill
  - release record in vault release-records (private)
limits:
  max_tool_calls: 200
  max_retries: 2
  timeout_minutes: 180
  stop_conditions:
    - any mandatory verification gate fails or lacks tooling
    - signing identity missing or fingerprint mismatch
    - debug artefact detected in release path
failure_handling: fail closed; publish nothing; report the exact failed gate and required remediation
verification: android-release-verification skill runs on the final artifacts; verdict release-approved required before publish
rollback: delete the published release (owner-approved); previous installable version remains available
---

# android-app-factory

## Overview

Implements ProductBrief §15.4 as a gated pipeline. Current status: **defined,
not executed** — the Kotlin+Compose template implementation and the first
real build land in Phase 8 (ROADMAP). Signing depends on the prepared vault
bootstrap workflow being run with authorisation (ADR-0005).

## Gate notes

- **verify-build** requires actual tooling (apksigner/aapt2/zipalign); a gate
  without tooling is `blocked`, and blocked gates stop the pipeline.
- **device-test** is executed by a human with the device; this workflow
  records the evidence, it never claims the run happened.
- APK ABI labels must match contents; universal vs arm64-only follows the
  app manifest, not marketing preference.
