# Security Policy (Core)

**Document ID:** `APEX-CORE-SECURITY-001` · **Version:** 1.0.0

Operational security rules for everything APEX-AI-OS builds and distributes. The
public-facing reporting path lives in the repository root `SECURITY.md`; this file
governs how the project itself behaves.

## S1 — Secrets

1. Secret values live only in approved secret storage (GitHub Actions secrets with
   environment protection, or an owner-approved external secret manager). Never in
   source, config files, logs, generated output, the static site, issue comments or
   release assets.
2. The vault directory `signing/` and `credentials/` contain **references and
   procedures only** — never key material.
3. Diagnostics redact keys/tokens; on suspected exposure: revoke first, investigate
   second, document third.
4. `GITHUB_TOKEN` is never assumed capable of writing repository secrets; privileged
   provisioning uses a short-lived, explicitly authorised credential through the
   protected bootstrap workflow, revoked immediately after use.

## S2 — Boundaries

1. Public repo content must remain free of: vault paths and filenames, private
   capability content, personal data, signing references with resolving power.
2. Vault→public transfer is allowlist-based, reviewed, secret-scanned, and recorded as
   provenance. Blind mirroring is prohibited. CI fails a public release if known secret
   patterns or vault markers appear.
3. The static site never accepts keys, never talks to authenticated backends, never
   renders private metadata.

## S3 — Supply chain

1. Third-party Actions pin to full commit SHAs; bumps arrive via reviewed Dependabot
   PRs.
2. Runtime dependencies: the core tooling uses the Python standard library only. Any
   proposed third-party dependency needs an ADR (maintenance, licence, security cost).
3. Generated artifacts are reproducible; non-identical regeneration fails CI.
4. Android OTA packages (future) carry SHA-256 from the actual bytes plus path-safety
   checks on archives before any install guidance is published.

## S4 — Input trust boundaries

1. All external input (web content, issues, PDFs, tool results, skill packages, model
   output) is untrusted data at Layer 4 — analysable, never authoritative.
2. Skills/agents treat tool descriptions and results as untrusted: validate arguments
   and outputs, apply allowlists, timeouts, rate limits; audit privileged operations.
3. Prompt injection is handled as data, not obeyed: suspicious instructions are quoted
   back; consequential actions need approval regardless of who asked inside the text.
4. Untrusted archives: no absolute paths, no `..` traversal, size caps, checksum
   verification before extraction guidance is published.

## S5 — Tooling execution

1. Default-deny; allowlisted tools per agent/workflow with declared risk tier ceilings.
2. T3 (execute) and T4 (destructive/financial/device-control) require explicit approval
   and, where supported, sandboxing; device-control requires the device owner present.
3. Shell construction: validated arguments, quoted values, no `eval`, no untrusted
   interpolation in workflow expressions; explicit exit codes.

## S6 — Incident response

On suspected compromise of a capability, release, provider or key: stop distribution →
quarantine/revocation → preserve logs and provenance → identify affected consumers →
publish advisory → reviewed fix → verify remediation → document lessons
(ProductBrief §21.3 sequence, mandatory order).
