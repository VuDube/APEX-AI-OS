# Connectors Registry

Status: **zero admitted entries** — same discipline as the MCP registry
(`../mcp/documentation/admission-policy.md` applies mutatis mutandis).

## Scope

Non-MCP integrations: REST APIs, CLIs, SDKs, web UIs, Android intents —
anything a capability consumes that is not an MCP server and not a model
provider (providers live in `../providers/`).

## Categories anticipated (with their evidence gates)

- GitHub repositories/Actions/releases — needs token-scope analysis + health check.
- Filesystem/document processing — needs path-traversal review.
- Browser/web research — needs destination allowlist.
- Build/test/lint tooling — needs supply-chain pinning.
- Android device actions — T4 by default; only where a host explicitly
  exposes the action, with owner presence.

Each admitted entry records interface type, licence, auth model, risk tier,
supported hosts and a real health check per
`quality/schemas/connector-registry.schema.json`.
