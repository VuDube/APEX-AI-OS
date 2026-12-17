# Phase 0 Source & Environment Audit Report

**Report ID:** `APEX-REPORT-PHASE0-001` · **Date:** 2026-12-17 (UTC)
**Executor:** APEX engineering agent (GitHub plugin, authenticated as @VuDube)
**Companion:** `sources/upstream-registry.json`, `sources/licence-audit/2026-12-17-phase0-audit.md`, ADR-0001…0005

## 1. Repository and working tree

| Item | Observed value | Evidence |
|---|---|---|
| Owner identity | `VuDube` (id 196257520) | authenticated get_me, 2026-12-17 |
| APEX-AI-OS | public, branch `main` @ `6e52fe1d75596a5f9757729a4e0768eb86f2e4c1` | list_branches + anonymous HTTP 200 |
| Pre-existing content | `AGENTS.md` (36,309 B), `ProductBrief.md` (72,786 B) | tree listing at commit |
| Spec equality | uploaded AGENTS(6).md/ProductBrief(3).md SHA-256 **identical** to committed files (`d9f0f74c…`, `973b98db…`) | local sha256sum diff (no diff lines) |
| APEX-AI-OS-VAULT | exists, **empty** (no commits; API 409 empty-repository) | contents API response |
| Vault visibility | asserted private by owner; badge confirmation left to owner (automation cannot verify/change) | ADR-0001 |

## 2. Supplied source material

- `AOS2.0.pdf` — 202 pages; page 1 = the 30-entry source inventory; the
  inventory is consolidated (with corrections and status) in
  `sources/upstream-registry.json`. PDF claims are treated as unverified
  until independently confirmed (AGENTS.md §1.2).
- `Pasted Content_*.txt` — byte-equal in content to AGENTS.md (duplicate
  copy; no unique material).
- ProductBrief §18.1 notes retained: item 28 blank; item 25 split into two
  repos (SRC-25/SRC-25b); item 11 successor-redirect caution.

## 3. Upstream audit at pinned commits (2026-12-16)

| Source | Pinned commit | Licence observed | Decision |
|---|---|---|---|
| Yhoanes/antigravity-android | `50c056cd902f93189922c1949707e81ab8ee1b2b` (v2.41.1, 2026-12-15) | LICENSE+NOTICE present; mixed/upstream restrictions pending full review | reference |
| Yhoanes/antigravity-android-plugins | `382582eb563e507ae4230b248158e965b8c10fa9` (2026-12-06) | **no root LICENSE** → all-rights-reserved pending audit | reference |
| newo-ether/Agora | `91e291e8cbf46563b9751351f5e8eeecaa996b3e` (2026-12-16) | GPL-3.0 (full text read) | reference |
| Soodok/Deepseek-Harness-Local-Android | `72c35deb6c40785d3484aa781ce87753331678f7` (2026-12-16) | MIT (repo) + AGPL-3.0 runtime per commit message | reference |

Key catalogue observations (plugins README @ pinned commit): live
`catalog.json` endpoint; app v2.31.1+ merges it into "Customizations →
Marketplace"; ARM64/Bionic packages; install = extract + path-normalize +
exec-permissions + enable. Catalogue file size 162,102 B (fetched-not-parsed;
schema validation deferred to adapter phase with pinned app version).

## 4. Owner decisions (Phase 0 questions, answered 2026-12-17)

1. Licence: **MIT** (code) — recorded ADR-0002 (+ CC BY 4.0 content).
2. Intent: **non-commercial now** — strict inbound filtering.
3. First app template: **Kotlin + Jetpack Compose** — ADR-0004.
4. Router: **BYOK-only v1** — ADR-0003.
5. Signing: **prepare, defer run** — ADR-0005.
6. Device facts: **defer to device session** — `docs/android/redmi-15c-device-discovery.md` (pending_discovery).
7. Vault visibility: **private as specced** — ADR-0001 (owner to verify badge).

## 5. Specification verification

- Agent Skills specification re-checked live at agentskills.io (2026-12-17):
  required `name`/`description`; optional `license`, `compatibility`,
  `metadata` (map), `allowed-tools` (experimental); naming rules; progressive
  disclosure; `skills-ref validate` reference tool. Our schema
  (`quality/schemas/skill-frontmatter.schema.json`) implements exactly this
  surface, with APEX metadata confined to `x-apex-*` keys inside `metadata`.

## 6. Contradictions and stale claims found

1. PDF-era free-API claims (items 29/30) — treated as volatile; no provider
   records shipped; BYOK-only decision removes dependence.
2. PDF-era device memory budgets — recorded as hypotheses; no numeric
   performance targets shipped anywhere in this repository.
3. "Understand-Anything" successor ambiguity (item 11) — recorded in
   registry entry SRC-11 with redirect-confirmation caution.

## 7. Phase 0 exit assessment

- Source register: **done** (`sources/upstream-registry.json`, 31 entries).
- ADRs: **done** (ADR-0001…0005).
- Device facts: **blocked** (owner-deferred; documented gate).
- Approved architecture/boundaries: **done** (ADRs + core/ policies).
- Unresolved critical licence/security questions: **none** for foundation
  scope (Yhoanes restrictions handled by zero-import posture).

Phase 0 → Phase 1/2 execution approved on this basis.
