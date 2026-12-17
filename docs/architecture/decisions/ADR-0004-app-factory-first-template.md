# ADR-0004 — App Factory First Template: Kotlin + Jetpack Compose

**Date:** 2026-12-17 · **Status:** Accepted · **Deciders:** owner (@VuDube)

## Context

ProductBrief §25 (decision 6) requires choosing the first Android app
template; AGENTS.md §15 Phase 8 mandates "implement one real template first".
Options: Kotlin/Compose, Capacitor, React Native/Expo, WebView/PWA shell.
Target device context: Redmi 15C, 4 GB RAM (exact variant pending device
discovery); Android guidance favours AGP 8.5.1+/NDK r28+ for 16 KB page-size
compatibility where native code exists.

## Decision

Kotlin + Jetpack Compose is the first template. Rationale: native baseline
footprint (critical at 4 GB RAM), cleanest 16 KB page-size compliance path,
no JS-engine dependency, first-class Android toolchain support, minimal APK
size. Other templates (Capacitor, RN/Expo, WebView/PWA) remain planned and
are implemented only when a project's requirements justify them.

## Template policy

1. `app-factory/templates/kotlin-compose/` defines the template contract
   (structure, toolchain pins, verification hooks). The full template source
   lands in Phase 8 as the first real implementation — this foundation ships
   the contract, schema and manifest template, not stub app code.
2. Generated apps get per-app manifests (`quality/schemas/app-manifest.schema.json`)
   with pinned toolchains, ABI list, permissions+rationale, signing
   identity reference.
3. Native libraries: 16 KB alignment checks mandatory when present
   (PB §15.7); otherwise marked not_applicable.

## Alternatives considered

- Capacitor first — larger APK, WebView-engine variability on low-RAM
  devices; better for web-reuse projects, not for the factory's first
  reference pipeline.
- React Native/Expo first — heavier baseline memory; JS ecosystem updates
  add supply-chain surface.
- WebView/PWA first — weakest capability, Play-policy risk; rejected as the
  reference template.

## Consequences

- Phase 8 must deliver the real template before any APK release.
- Signing remains blocked until the authorised bootstrap runs (ADR-0005).

## Verification plan

`android-template-validation.yml` (Phase 8): builds release variant,
verifies identity/debuggable/ABI/16 KB, produces checksums — all recorded as
evidence before any publish.
