# Android Application Factory

**Status:** governance + schema + first-template contract implemented; **no
app source, no builds, no signing** (Phase 8). This factory is not a fake
app generator — nothing ships until a real source project passes the full
pipeline (ProductBrief §15.1).

## Components

| Path | Purpose | State |
|---|---|---|
| `manifests/` | App manifests (per-app records) | schema ready; zero registered apps |
| `templates/kotlin-compose/` | First template (ADR-0004) | contract + manifest template; real source lands Phase 8 |
| `scripts/` | Factory automation | Phase 8 |
| `verification/` | Release gate checklists | documented |
| `documentation/` | Factory guides | minimal, accurate |

## Factory rules (from ProductBrief §15)

1. Manifest first: no app exists without a schema-valid `app-manifest.json`
   (unique application ID, monotonic version code, pinned toolchain, ABI
   list, permissions-with-rationale, signing identity reference).
2. Release builds only; `debuggable=false` verified from the artifact.
3. Persistent per-app signing identity via the vault bootstrap (ADR-0005) —
   a new keystore per release is prohibited (breaks update continuity).
4. 16 KB page-size checks mandatory when native libraries are present;
   record tooling + result.
5. Direct `.apk` Release asset (never ZIP-only), SHA256SUMS, notes,
   fingerprint, SBOM/provenance where supported.
6. Device claims only from recorded physical-device runs (Redmi 15C
   discovery session; currently `pending_discovery`).
