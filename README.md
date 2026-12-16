# APEX-AI-OS

**A GitHub-centred, cross-platform AI capability ecosystem.** One governed source of reusable skills, specialist-agent contracts, bounded workflows, registries, provider metadata and templates — authored once as canonical content, generated into host-specific packages, and tested per host before any capability is advertised as working.

**Status: foundation (Phase 0–2 of the roadmap).** Nothing in this repository should be treated as device-tested or integration-verified until evidence appears under `quality/reports/`. See [`ROADMAP.md`](./ROADMAP.md) for the honest, phase-by-phase state.

## What this repository is

| Directory | Purpose | State |
|---|---|---|
| [`core/`](./core/) | Constitution, policies and common contracts that govern every capability and agent | Implemented — versioned policies |
| [`.agents/skills/`](./.agents/skills/) | Canonical portable skills in Agent Skills format | 6 seed skills, schema-validated |
| [`agents/`](./agents/) | Specialist role contracts and orchestration rules | 11 role contracts + orchestration rules |
| [`workflows/`](./workflows/) | Bounded procedural definitions (trigger → steps → gates → verification) | 7 workflows |
| [`quality/`](./quality/) | Schemas, validators, tests, evals, requirement register, reports | Validators + stdlib test suite |
| [`tools/`](./tools/) | Skill Forge, catalog builder, adapter compiler, provider verifier | Implemented, unit-tested |
| [`catalog/`](./catalog/) | **Generated** machine-readable marketplace indexes | Generated — do not edit by hand |
| [`adapters/`](./adapters/) | Per-host adapter declarations and compatibility records | Declared, `not_assessed` per host |
| [`providers/`](./providers/) | BYOK provider catalogue (no provider router in v1) | Catalogue schema; zero verified providers |
| [`mcp/`](./mcp/) · [`connectors/`](./connectors/) | Tool/integration registries with admission policy | Registries with admission policy, zero entries |
| [`android-ota/`](./android-ota/) | Yhoanes Antigravity Android OTA integration material | Observations + DRAFT schema pending pin validation |
| [`app-factory/`](./app-factory/) | Android application factory (Kotlin+Compose first) | Manifest schema + governance; builds come in Phase 8 |
| [`site/`](./site/) | Static public marketplace (GitHub Pages) | Implemented statically; deployment unverified |
| [`sources/`](./sources/) | Upstream registry, provenance, licence audits | Phase 0 audit recorded |
| [`docs/`](./docs/) | Architecture decisions (ADRs), device discovery, guides | ADR-0001…0005 recorded |

The private companion repository **APEX-AI-OS-VAULT** holds confidential projects, private capabilities, protected configuration and release-credential references. Its boundary rules live in [`core/security-policy.md`](./core/security-policy.md); no private content may enter this public repository or anything generated from it.

## Non-negotiable ground rules

1. **Evidence over assertion.** Completion claims require an observed file, command result, test report or release asset. Statuses use the truthfulness vocabulary in [`core/evidence-policy.md`](./core/evidence-policy.md).
2. **Zero mock production behaviour.** No fake data, simulated integrations or placeholder success paths. See [`core/zero-mock-policy.md`](./core/zero-mock-policy.md).
3. **Canonical once, generated per host.** Skills are authored under `.agents/skills/`; host packages are produced by `tools/adapter-compiler/` and validated per host before being advertised.
4. **Fail closed.** Invalid manifests, failed scans or licence uncertainty block publication.
5. **Public/private boundary.** Sync from the vault to the public repo is allowlist-based and reviewed; never a mirror.
6. **BYOK only.** No provider keys are stored, proxied or routed by this project in v1 (ADR-0003).

## Quick start

```bash
# validate the whole repository (skills, agents, workflows, registries, secrets)
python3 quality/validators/apex_validate.py --all

# run the test suite (Python 3.9+, stdlib only)
python3 -m unittest discover -s quality/tests -t . -v

# regenerate the marketplace catalogue deterministically
python3 tools/catalog-builder/build_catalog.py --repo-root .

# compile host adapter bundles into ./build/adapters (never committed)
python3 tools/adapter-compiler/compile_adapters.py --repo-root . --out build/adapters
```

Requirements: Python 3.9+ with the standard library only. No third-party packages are required for validation, tests or catalogue generation.

## Installation targets

Skill bundles install into hosts that implement the [Agent Skills specification](https://agentskills.io/specification). Per-host instructions appear in each adapter directory under `adapters/<host>/`. A capability is listed as installed **only** after the host itself confirms installation; download completion is never treated as installation. See [`INSTALL.md`](./INSTALL.md).

## Licence

- Original code: [MIT](./LICENSE).
- Original written content (documentation, skill instructions, policies): [CC BY 4.0](./LICENSE-CONTENT) unless a file declares otherwise.
- Imported third-party content: admitted only through the provenance pipeline in [`sources/`](./sources/); licences travel with the content.

## Governance documents

- Normative specification: [`ProductBrief.md`](./ProductBrief.md)
- Agent engineering rules: [`AGENTS.md`](./AGENTS.md)
- Constitution and policy set: [`core/`](./core/)
- Security disclosure path: [`SECURITY.md`](./SECURITY.md)
- Requirements register: [`quality/requirements/register.json`](./quality/requirements/register.json)
