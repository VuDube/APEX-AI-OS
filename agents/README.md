# Agents — Roles, Contracts and Orchestration

Specialist roles as **instruction packages**: precise contracts that a host
model adopts when activated. This is not a claim that any platform provides
separate model instances or true parallel subagents — on most hosts these
contracts are adopted sequentially by the same model (ProductBrief §8.1).

## Role catalogue (seed set — 11 of 23 planned)

| Agent ID | Role | Max tier | Contract |
|---|---|---|---|
| `apex-orchestrator` | APEX Orchestrator | T2 | [roles/apex-orchestrator.md](./roles/apex-orchestrator.md) |
| `requirements-analyst` | Requirements Analyst | T1 | [roles/requirements-analyst.md](./roles/requirements-analyst.md) |
| `research-evidence-analyst` | Research and Evidence Analyst | T1 | [roles/research-evidence-analyst.md](./roles/research-evidence-analyst.md) |
| `principal-architect` | Principal Architect | T2 | [roles/principal-architect.md](./roles/principal-architect.md) |
| `software-engineer` | Software Engineer | T2 | [roles/software-engineer.md](./roles/software-engineer.md) |
| `security-engineer` | Security Engineer | T2 | [roles/security-engineer.md](./roles/security-engineer.md) |
| `qa-test-engineer` | QA/Test Engineer | T2 | [roles/qa-test-engineer.md](./roles/qa-test-engineer.md) |
| `release-engineer` | Release Engineer | T3 | [roles/release-engineer.md](./roles/release-engineer.md) |
| `android-engineer` | Android Engineer | T3 | [roles/android-engineer.md](./roles/android-engineer.md) |
| `documentation-engineer` | Documentation Engineer | T2 | [roles/documentation-engineer.md](./roles/documentation-engineer.md) |
| `code-quality-reviewer` | Code Quality Reviewer | T1 | [roles/code-quality-reviewer.md](./roles/code-quality-reviewer.md) |

The remaining roles from the ProductBrief §8.1 list (Product Strategist,
Frontend/Backend/Cross-platform Engineers, AI/LLM Engineer, MCP/Integration
Engineer, UI/UX Director, Design Quality Reviewer, Performance Engineer,
DevOps/CI Engineer, Marketing/Growth Strategist, Business Analyst, Data
Analyst) are **planned, not defined**: they will be added only with complete
contracts and evaluations — never as placeholder files (ROADMAP, Phase 7).

## Contract requirements

Every contract (frontmatter, schema: `quality/schemas/agent.schema.json`)
declares: stable ID + version; role and mission; responsibilities AND
explicit exclusions; input/output contract; allowed skills and tool IDs;
permission ceiling; delegation/handoff format; approval requirements;
failure/escalation rules; verification steps; supported host matrix.

Orchestration rules: [orchestration/orchestration-rules.md](./orchestration/orchestration-rules.md)
