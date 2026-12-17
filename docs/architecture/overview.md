# Architecture Overview

**Version:** 1.0.0 · **Date:** 2026-12-17

## Logical architecture

```text
USER / MOBILE CONTROL CENTRE
          |
          v
CAPABILITY DISCOVERY + POLICY CHECK        (site/, catalog/, core policy gates)
          |
          v
APEX CORE                                  (core/ constitution + policies)
  |       |        |        |
Skills  Agents  Workflows  Registry       (.agents/skills/, agents/, workflows/, registries)
  |       |        |        |
  +-------+--------+--------+
          |
          v
CANONICAL CAPABILITY MODEL                 (typed frontmatter contracts)
          |
          v
VALIDATION + PROVENANCE + LICENCE GATES    (quality/validators, sources/)
          |
          v
ADAPTER COMPILER                           (tools/adapter-compiler -> build artifacts)
  |       |        |        |
CLI     Android   Plugin   Web prompt
hosts   hosts     hosts    packages     (adapters/<host>/ declarations)
          |
          v
EXECUTION ROUTER
  |            |                |
On-device   GitHub Actions   Approved external service
light tasks finite jobs      persistent services (none in v1)
          |
          v
EVIDENCE, LOGS, TEST RESULTS, RELEASES    (quality/reports/, release records)
          |
          v
PUBLIC APEX-AI-OS  <---->  PRIVATE APEX-AI-OS-VAULT
(allowlist-only sync, reviewed)
```

## Component map

| Component | Path | Notes |
|---|---|---|
| Policies/constitution | `core/` | Layer 1; conflict resolution upward |
| Canonical skills | `.agents/skills/` | Agent Skills spec; flat dirs |
| Agent contracts | `agents/roles/` | Instruction packages, not runtime instances |
| Workflows | `workflows/` | Bounded, gated, verifiable |
| Registries | `providers/`, `mcp/`, `connectors/` | Evidence-gated admission; empty at foundation |
| Schemas | `quality/schemas/` | JSON Schema subset, enforced in CI |
| Validators | `quality/validators/` | stdlib-only; exit-code driven |
| Generators | `tools/` | Deterministic outputs; hand-editing prohibited |
| Generated catalogue | `catalog/` | Reproducible; CI byte-checks |
| Adapters | `adapters/` | Declarations + compatibility records |
| Static site | `site/` | Reads generated catalogue; no backend |
| Provenance | `sources/` | Upstream registry; licence audits |
| Vault | APEX-AI-OS-VAULT | Private; signing refs; audit records |

## Execution placement (normative)

See `ProductBrief.md` §5.4. Summary: browsing on-device; validation and
generation in finite CI jobs; heavy builds in CI; persistent services
require a separately approved runtime (none approved in v1). GitHub Actions
is not a server; Pages is not a backend.

## Current implementation state

Foundation release (Phase 0–2): canonical machinery + seed capabilities are
implemented and locally validated (`implemented_unverified` →
`schema_validated` via CI); every adapter is `not_assessed`; no APK, no
verified provider, no admitted MCP/connector entries, no device evidence.
Details: `ROADMAP.md` and `quality/requirements/register.json`.
