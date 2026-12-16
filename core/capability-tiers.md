# Capability Tiers

**Document ID:** `APEX-CORE-TIERS-001` · **Version:** 1.0.0

Two tier systems govern APEX-AI-OS: **tool risk tiers** (how dangerous an action is)
and **host compatibility tiers** (how integrated a host is). A skill cannot elevate its
own tier; an agent cannot bypass a tool's controls; a prompt is never authorisation.

## T1. Tool risk tiers

| Tier | Meaning | Default posture |
|---|---|---|
| **T0** | Read-only public information (fetch docs, read public repo files) | allowed by policy |
| **T1** | Read-only access to user/private resources | explicit connection + scoped permission |
| **T2** | Write/update user resources (files, issues, config) | per-action or pre-approved bounded permission |
| **T3** | Execute code/shell/scripts/remote commands | disabled by default; explicit approval + sandbox |
| **T4** | Destructive, financial, security-sensitive or device-control operations | explicit informed approval; strong verification; owner present for device control |

Escalation rules: T0→T1 needs the resource owner's scoped grant; T2 actions are logged
with target + diff summary; T3 requires the sandbox question answered first (where does
this execute, what can it reach); T4 additionally requires verification of the real
side effect after execution. Every registered tool records its tier in
`mcp/registry.json` / `connectors/registry.json`; unlisted = not usable by automation.

## T2. Host compatibility tiers

| Tier | Name | Criteria (all required) |
|---|---|---|
| **A** | Native verified | host-native skill/plugin/agent/tool integration verified against a pinned host version with a recorded test |
| **B** | Rich supported | skills plus documented subset of agents/tools/MCP working, with declared limitations, at a pinned version |
| **C** | Prompt/API assisted | prompt packs or user-configured APIs; no native skill/plugin support claimed |
| **D** | Reference only | documentation or copyable instructions; no executable integration |

Per-capability status values: `not_assessed`, `planned`, `implemented`,
`schema_validated`, `integration_tested`, `device_tested`, `deprecated`,
`unsupported`. Compatibility tiers change only through recorded host tests at pinned
versions; displaying Markdown does not promote a host to A. The catalogue exposes
per-host status — global badges must not hide per-version differences.

## T3. Current tier assignments (Phase 0/2 declarations — honest)

| Host | Tier | Status | Basis |
|---|---|---|---|
| Yhoanes Antigravity Android | C (target A) | not_assessed | catalogue endpoint observed; no package published or installed yet |
| Agora | D | not_assessed | GPL-3.0 host observed; import/config path untested |
| DSH Mobile | D | not_assessed | MIT host observed; extension schema untested |
| Antigravity desktop | B (target A) | not_assessed | Agent Skills spec alignment; no install test run |
| Claude Code | B (target A) | not_assessed | Agent Skills spec alignment; no install test run |
| Codex | B (target A) | not_assessed | Agent Skills spec alignment; no install test run |
| OpenCode | B (target A) | not_assessed | `.agents/skills` documented; no install test run |
| Kilo Code | D | not_assessed | skill locations not yet verified from current docs |
| Gemini CLI | B (target A) | not_assessed | skills docs referenced; no install test run |
| Mistral Vibe CLI | D | not_assessed | plugin format experimental/version-sensitive |
| Manus / ChatGPT / Gemini app / AI Studio / z.ai | C–D | not_assessed | prompt-pack/import surfaces only |

Updates to this table require the evidence class in `core/evidence-policy.md` and a
catalogue regeneration.
