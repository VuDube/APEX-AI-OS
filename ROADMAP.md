# Roadmap — APEX-AI-OS

**Status truthfulness rule:** this file is a plan. An item being listed here is not
evidence it works. Actual status lives in `quality/requirements/register.json` and
`quality/reports/`. Never document a feature as available merely because it appears in
this file (AGENTS.md §12.4).

Phases follow `AGENTS.md` §15 / `ProductBrief.md` §22. Current state: **2026-12-17**.

| Phase | Scope | Status | Evidence |
|---|---|---|---|
| 0 — Source & environment audit | Repo identity, upstream audit at pinned commits, licence decisions, ADRs, device-discovery plan | **in_progress** (device facts blocked) | `sources/`, `docs/architecture/decisions/`, `quality/reports/phase-0-source-audit.md` |
| 1 — Repository foundation | Skeletons, policies, schemas, CI validation, provenance registry, secret scanning | **implemented_unverified → schema_validated via CI** | CI runs of `validate.yml` |
| 2 — Canonical capabilities | Skill schema/validator, 6 seed skills, agent/workflow contracts, generated catalogue, tests/evals | **implemented_unverified** (validators + tests pass locally; evals defined, not executed) | `quality/tests`, `quality/evals`, `catalog/` |
| 3 — Marketplace | Static site, search/filter, install guidance, truthful status display | **implemented_unverified** (Pages deployment pending enablement) | `site/`, `deploy-pages.yml` |
| 4 — Platform adapters | Per-host packaging + install/execution tests at pinned versions | **planned** — adapter declarations exist, all statuses `not_assessed` | `adapters/` |
| 5 — Android hosts (Agora, DSH) | Documented import/config paths tested at exact app versions | **planned** | — |
| 6 — MCP & providers | Registry entries admitted with verification evidence; BYOK guides | **in_progress** (machinery shipped; zero verified entries by design) | `mcp/`, `providers/`, `tools/provider-verifier/` |
| 7 — Domain kits | Licence-cleared capability packs, evals, publication | **planned** | — |
| 8 — App factory | Kotlin+Compose template, release pipeline, signing bootstrap run | **planned** — signing bootstrap prepared, awaiting authorised run (ADR-0005) | `app-factory/`, vault `signing-bootstrap.yml` |
| 9 — Device validation | Redmi 15C performance, install, runtime, recovery evidence | **blocked** — device discovery session required | `docs/android/redmi-15c-device-discovery.md` |
| 10 — Production hardening | Supply chain, incident response drills, maintenance automation | **planned** | — |

## Explicitly blocked items (need the owner)

1. **Redmi 15C device discovery** — exact model/SoC/OS build must be read from the
   physical device (ProductBrief §14.1). Tracking issue: `device-discovery`.
2. **Signing bootstrap run** — workflow is prepared (`APEX-AI-OS-VAULT
   .github/workflows/signing-bootstrap.yml`) but requires one-time authorisation of a
   short-lived credential with Actions-secrets write, in a protected environment
   (ProductBrief §15.5). Tracking issue: `signing-bootstrap`.
3. **GitHub Pages enablement** — the marketplace site deploys via `deploy-pages.yml`;
   Pages must be enabled once (source: GitHub Actions) before deployment can succeed.
   Tracking issue: `pages-enablement`.
4. **Upstream import admission** — no third-party content is imported in the foundation
   release; each of the 30 inventoried sources requires per-file licence review before
   anything is admitted (`sources/upstream-registry.json`). Tracking issue:
   `upstream-admission`.

## Deferred by decision

- Provider router: excluded from v1 (BYOK-only, ADR-0003).
- Persona/distillation capabilities: not included; would require informed consent,
  lawful source material and anti-impersonation safeguards (ProductBrief §25.10).
- Remaining agent roles beyond the 11 seeded contracts: added in Phase 7 when each can
  ship with a complete contract and evaluations (no placeholder files).
