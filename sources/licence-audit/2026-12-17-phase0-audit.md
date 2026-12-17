# Licence Audit — Phase 0 (2026-12-16/17)

**Auditor:** APEX engineering agent on behalf of @VuDube
**Method:** GitHub REST API (authenticated), direct file reads at pinned
commits, commit metadata verification.
**Scope:** the four primary Android integration targets.

## Findings

| Source | Pinned commit | Licence evidence | Posture |
|---|---|---|---|
| Yhoanes/antigravity-android | `50c056cd902f93189922c1949707e81ab8ee1b2b` (2026-12-15, v2.41.1) | LICENSE (13,413 bytes) + NOTICE (3,405 bytes) present; mixed/upstream restrictions flagged pending full review | Reference only; no redistribution |
| Yhoanes/antigravity-android-plugins | `382582eb563e507ae4230b248158e965b8c10fa9` (2026-12-06) | **No LICENSE file at root** (observed tree: README.md, catalog.json, assets/, plugins/) | All-rights-reserved pending audit; catalogue endpoint observation only |
| newo-ether/Agora | `91e291e8cbf46563b9751351f5e8eeecaa996b3e` (2026-12-16) | LICENSE read: GNU GPL-3.0 (full text fetched, SHA f288702d2fa16d3cdf0035b15a9fcbc552cd88e7) | GPL-3.0 confirmed; no code incorporation |
| Soodok/Deepseek-Harness-Local-Android | `72c35deb6c40785d3484aa781ce87753331678f7` (2026-12-16) | LICENSE read: MIT, "Copyright (c) 2026 Soodok"; commit message references AGPL-3.0 standalone runtime | MIT (repo); runtime component AGPL-3.0 per upstream statement |

## Consequences applied

1. All four recorded `reference` adoption decisions in
   `upstream-registry.json`; zero imports.
2. Yhoanes catalogue schema work proceeds as **observation** (endpoint +
   README-documented behaviour) with the OTA package schema marked DRAFT
   until validated against the pinned app version on a real device.
3. anthropics/skills (SRC-06) licence claim from ProductBrief (Apache-2.0)
   is recorded as **not yet audited by us** — reference only.

## Re-audit triggers

- Any upstream pin change (via `workflows/upstream-update-review.md`).
- Any proposed import from these sources.
- Scheduled quarterly re-check (documented drift checks, not continuous
  monitoring).
