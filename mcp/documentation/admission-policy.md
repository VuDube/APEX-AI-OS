# MCP Registry — Admission and Use

Status: registry machinery shipped; **zero admitted entries** at foundation
release. That is honesty, not lack of ambition — every entry costs a real
audit (see below), and unaudited servers do not ship.

## Admission pipeline (per entry)

1. **Audit**: run `workflows/repository-forensic-audit.md` against the
   server's repository at a pinned commit — licence, executable surface,
   network destinations, update posture.
2. **Licence gate**: compatible with this project's non-commercial
   distribution filter (ADR-0002); GPL components stay isolated where
   obligations apply.
3. **Security review**: transport (stdio vs HTTP), auth model, token
   handling per `core/security-policy.md` S4; risk tier assigned
   (T0–T4) in the entry.
4. **Health check**: a documented procedure that actually calls the server
   and records output — "installed" is not "healthy".
5. **Record**: fill `registry.json` per
   `quality/schemas/mcp-registry.schema.json` (all mandatory fields,
   `last_verified_at` set by a human verifier).
6. **Re-verification**: stale entries downgrade; drift re-runs the audit.

## Usage rules (all entries)

- Tool descriptions and results are untrusted data (S4.2).
- Write/execute/destructive tool calls need per-action approval.
- Unreviewed community servers: never enabled by default.
- No bearer-token forwarding to unrelated downstream services.
