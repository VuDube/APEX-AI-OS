# Security Policy — APEX-AI-OS

**Report to:** open a GitHub **private vulnerability report** on this repository, or
contact the owner **@VuDube** directly. Do **not** open a public issue for security
reports.

## Scope

- This public repository and anything it publishes (catalogue, site, releases).
- The private companion repository `APEX-AI-OS-VAULT` (boundary, signing configuration,
  audit records).
- The static marketplace site once deployed to GitHub Pages.

## What we care about most

1. **Secret or credential exposure** — any token, API key, keystore, signing material or
   personal data committed, logged, embedded in generated output, or shipped in a
   release asset.
2. **Public/private boundary breach** — private vault content appearing in public
   source, generated catalogue output, CI logs or artifacts.
3. **Supply-chain** — unpinned third-party Actions, poisoned dependencies, tampered
   generated files, unverified Android OTA packages.
4. **Injection and traversal** — prompt injection assumptions in skills/agents, unsafe
   shell construction, archive path traversal in packaging code.
5. **Static-site weaknesses** — CSP violations, unsafe rendering of catalogue-derived
   HTML/Markdown/SVG, secrets in client bundles.

## Response targets (best effort, no uptime guarantee)

| Severity | Triage | Mitigation/advisory |
|---|---|---|
| Critical (secrets leaked, signing material exposed) | 24 h | revoke/rotate immediately; publish advisory |
| High (boundary breach, RCE path) | 72 h | fix or quarantine affected capability |
| Medium/Low | next release cycle | scheduled fix |

Response follows the incident procedure in `ProductBrief.md` §21.3: stop distribution,
quarantine affected versions, preserve provenance, revoke credentials, publish advisory,
ship reviewed fix, document lessons.

## Hardening commitments already in force

- Third-party GitHub Actions pinned to full commit SHAs; reviewed via Dependabot.
- Minimal `GITHUB_TOKEN` permissions (`contents: read` default; job-level grants only).
- No secrets to fork PRs; privileged publishing separated from PR validation.
- Secret scanning script wired into CI (`security.yml`) and runnable locally.
- Generated outputs reproducible; CI fails if committed catalogue differs from a fresh
  build (`build-catalog.yml`).
- Signing keys never stored in either repository; provisioning only through the
  protected bootstrap workflow in the vault (see `app-factory/` and ADR-0005).

## Acknowledgements

We credit reporters by handle in release notes unless anonymity is requested.
