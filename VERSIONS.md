# VERSIONS — APEX-AI-OS

Repository versioning and compatibility pinning policy, plus the current version
record.

## Current version

| Field | Value |
|---|---|
| Repository version | **0.1.0** (foundation, Phase 0–2) |
| Release date | 2026-12-17 |
| Scheme | SemVer — MAJOR: breaking policy/schema changes; MINOR: new capabilities/schemas; PATCH: fixes/docs |
| Normative docs | `AGENTS.md` 1.0.0 · `ProductBrief.md` 1.0.0 (unchanged this release) |

## Pinned external references (verified 2026-12-16/17 unless noted)

| Reference | Pinned value | Evidence |
|---|---|---|
| Agent Skills specification | As published at agentskills.io on 2026-12-17 (fields: name, description, license, compatibility, metadata, allowed-tools) | Live fetch during Phase 0 |
| Yhoanes/antigravity-android | commit `50c056cd902f93189922c1949707e81ab8ee1b2b` (v2.41.1, 2026-12-15) | GitHub API commit record |
| Yhoanes/antigravity-android-plugins | commit `382582eb563e507ae4230b248158e965b8c10fa9` (2026-12-06) | GitHub API commit record |
| newo-ether/Agora | commit `91e291e8cbf46563b9751351f5e8eeecaa996b3e` (2026-12-16, GPL-3.0) | GitHub API commit record |
| Soodok/Deepseek-Harness-Local-Android | commit `72c35deb6c40785d3484aa781ce87753331678f7` (2026-12-16, MIT) | GitHub API commit record |
| actions/checkout | v4.2.2 = `11bd71901bbe5b1630ceea73d27597364c9af683` | GitHub API tag→commit |
| actions/setup-python | v5.6.0 = `a26af69be951a213d495a4c3e4e4022e16d87065` | GitHub API tag→commit |
| actions/upload-artifact | v4.6.2 = `ea165f8d65b6e75b540449e92b4886f43607fa02` | GitHub API tag→commit |
| actions/deploy-pages | v4.0.5 = `d6db90164ac5ed86f2b6aed7e0febac5b3c0c03e` | GitHub API tag→commit |
| actions/dependency-review-action | v4.7.1 = `da24556b548a50705dd671f47852072ea4c105d9` | GitHub API tag→commit |
| actions/configure-pages | v5.0.0 = `983d7736d9b0ae728b81ab479565c72886d7745b` | GitHub API tag→commit |
| Python (CI) | 3.11 (stdlib only; no third-party runtime deps) | `validate.yml`/`test.yml` |

## Rules

1. Pins are updated only through reviewed pull requests (Dependabot opens them; humans
   approve them). A pin bump without a re-run of the relevant tests does not merge.
2. Upstream host compatibility is tracked per host in `adapters/<host>/adapter.json`
   with `pinned_upstream_refs` and `status`; a host upgrade re-runs the adapter test
   gate before any catalogue status changes.
3. The catalogue records `generator_version` and input SHA-256 hashes
   (`catalog/build-manifest.json`); any regressed generation fails CI.
