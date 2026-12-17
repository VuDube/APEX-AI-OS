# Kotlin + Jetpack Compose Template — Contract (Phase 8 target)

**Status:** contract defined; implementation deferred to Phase 8 (one real
template first — AGENTS.md §15; ADR-0004). This document is the template's
binding specification. No stub app code is shipped: a template that looks
built but was never built would violate the zero-mock policy.

## Toolchain policy (pins recorded per app at instantiation)

| Component | Policy |
|---|---|
| AGP | Current stable at Phase 8 start; ≥ 8.5.1 baseline per Android 16 KB guidance where applicable — pin and record actual choice |
| Gradle | Matching wrapper for chosen AGP |
| Kotlin | Current stable at Phase 8 start |
| compileSdk / targetSdk | Current stable at Phase 8 start |
| minSdk | 26 default (owner-adjustable per app needs, recorded in manifest) |
| NDK | Only if the app has native code; r28+ for the 16 KB default-compatible path (PB §15.7) |

Actual version numbers are chosen and pinned **at Phase 8 execution time**
from current official sources — this contract deliberately does not freeze
numbers that will be stale.

## Template structure (to be implemented)

```
kotlin-compose/
├── app/
│   ├── src/main/               # manifest, Compose entry, minimal single-activity shell
│   ├── build.gradle.kts        # release-only signing hooks reading env/secrets
│   └── proguard-rules.pro
├── build.gradle.kts            # version catalog, plugin pins
├── settings.gradle.kts
├── gradle/libs.versions.toml   # single pin source mirrored into app manifest
├── gradle/wrapper/
└── gradle.properties           # non-debuggable release defaults, no debuggability leaks
```

## Mandatory template behaviours

1. Release variant is the only publishable variant; `debuggable=false`.
2. Signing config resolves from environment/secrets — **never** from
   committed files; missing signing material fails the build loudly.
3. Version catalog (`libs.versions.toml`) is the single source of toolchain
   pins, mirrored into the app manifest at instantiation.
4. ABI output follows the app manifest (`arm64-v8a` default); an ABI label
   must match actual packaged libraries.
5. No native code by default; adding native deps triggers mandatory
   16 KB alignment checks (record tooling + result per PB §15.7).
6. Minimal permissions; each permission carries its rationale in the
   manifest record before build.

## Verification hooks (wired into `android-template-validation.yml` in Phase 8)

1. Validate manifest (schema) + wrapper/toolchain pins.
2. `gradle :app:testReleaseUnitTest` (or equivalent) green.
3. `gradle :app:assembleRelease` succeeds; artifact fingerprinted.
4. aapt2 badging: applicationId/label/version match manifest.
5. debuggable=false verified from artifact.
6. ABI listing matches claim; 16 KB checks when native libs present.
7. SHA256SUMS + SBOM/provenance generated.
8. Emulator/device smoke test where environment exists — else declared
   blocked, never faked.
