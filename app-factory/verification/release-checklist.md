# Release Verification Checklist (App Factory)

Applies to every Android release. Evidence column must be filled before the
release step executes; fail closed on gaps. Mirrors the
`android-release-verification` skill and AGENTS.md §10.2.

| # | Gate | Required evidence | Owner/role |
|---|---|---|---|
| 1 | Manifest valid (schema) | validator output, commit | android-engineer |
| 2 | Dependencies locked | lockfile state + pinned versions in manifest | android-engineer |
| 3 | Tests + static checks green | command + exit codes + commit | qa-test-engineer |
| 4 | Release-only build | build log, artifact path | android-engineer |
| 5 | Identity verified | aapt2 badging vs manifest (ID/label/version) | android-engineer |
| 6 | debuggable=false | tool output on artifact | android-engineer |
| 7 | ABI packaging correct | lib listing vs manifest claim | android-engineer |
| 8 | 16 KB checks (if native libs) | alignment tooling output | android-engineer |
| 9 | Signature verified | apksigner verify + fingerprint == inventory | release-engineer |
| 10 | SHA256SUMS + SBOM/provenance | generated files + hashes | release-engineer |
| 11 | Emulator/device smoke | recorded run (or blocked + environment named) | qa-test-engineer |
| 12 | Owner approval | approval record ref | owner |
| 13 | Direct APK asset published | release URL + re-fetch checksum match | release-engineer |
| 14 | Device install/upgrade (claims) | recorded physical-device run | owner (physical) |

Gates 1–13 are automatable in CI (Phase 8 workflow). Gate 14 is a human
physical action; until recorded, compatibility statements stay limited to
non-device claims.
