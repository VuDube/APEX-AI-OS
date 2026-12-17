# Quality — Schemas, Validators, Tests, Evals, Register, Reports

Governance machinery for everything this repository ships.

| Path | Purpose | Status |
|---|---|---|
| `schemas/` | JSON Schema subset contracts for all canonical artifacts | enforced by validator + CI |
| `validators/apex_validate.py` | stdlib-only CLI: skills, agents, workflows, registries, requirements, placeholders | `implemented_unverified` → CI |
| `tests/` | unittest suite (stdlib; fixtures isolated and labelled) | **49/49 passing locally** (2026-12-17) |
| `evals/` | LLM eval manifests for seed skills | `defined_not_executed` (honest) |
| `requirements/register.json` | traceability register (AGENTS.md §2.1) | 22 requirements mapped |
| `reports/` | dated evidence reports | Phase 0 audit recorded |

## Commands

```bash
python3 quality/validators/apex_validate.py --all      # exit 0 = clean
python3 -m unittest discover -s quality/tests -t .     # 49 tests
python3 tools/catalog-builder/build_catalog.py --repo-root . --check   # reproducibility gate
python3 scripts/security/secret_scan.py --repo-root .  # exit 0 = clean
```

## Evidence discipline

Tests prove local behaviour only (zero-mock policy). Integration evidence
requires real hosts/services and is recorded in `reports/` with command,
version, date, commit and redacted logs. Blocked integration checks are
recorded as blocked — never passed, never dropped.
