# Android OTA Integration (Yhoanes Antigravity for Android)

**Status:** observation phase — no OTA package published by APEX; schema
DRAFT pending validation against the pinned app version on a real device.

## Observed facts (pinned commits, 2026-12-16)

| Fact | Value | Evidence |
|---|---|---|
| App repo | Yhoanes/antigravity-android @ `50c056c` (v2.41.1, 2026-12-15) | commit metadata via API |
| Plugins repo | Yhoanes/antigravity-android-plugins @ `382582e` (2026-12-06) | commit metadata via API |
| Live catalogue endpoint | `https://raw.githubusercontent.com/Yhoanes/antigravity-android-plugins/main/catalog.json` | plugins README at pinned commit |
| In-app merge behaviour | App v2.31.1+ merges catalog.json into "Customizations → Marketplace" ("Built for Android" shelf) | plugins README at pinned commit |
| Package architecture | ARM64/Bionic (arm64-v8.0-A+); desktop x86/Electron redirected to ARM64 builds | plugins README |
| Install behaviour | Tap "+" extracts archive, normalizes $HOME/$PREFIX paths, sets exec permissions, enables plugin | plugins README |
| Licence posture | App: LICENSE+NOTICE present, mixed/upstream restrictions pending review; plugins repo: **no root LICENSE** — all-rights-reserved pending audit | root tree inspection at pinned commits |

## Consequences (fail-closed)

1. `schemas/ota-catalog-entry.schema.json` is DRAFT: modelled from README
   documentation only, **not yet validated** against the actual catalog.json
   at the pinned commit with the target app version. It must not drive
   package publication.
2. Any future package: SHA-256 computed from actual bytes, path-safety
   checks, install/enable/update/uninstall tests on the pinned app version,
   recorded as evidence before catalogue publication (AGENTS.md §6.4).
3. We redistribute nothing from upstream; packages contain APEX-original
   content only.
4. Catalogue publication requires owner approval (Publishing class) and a
   functional device test session (currently blocked — see
   `docs/android/redmi-15c-device-discovery.md`).
