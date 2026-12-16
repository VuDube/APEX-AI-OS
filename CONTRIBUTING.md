# Contributing to APEX-AI-OS

Thank you for considering a contribution. This project is governed by
[`AGENTS.md`](./AGENTS.md) and [`ProductBrief.md`](./ProductBrief.md). Contributions
that conflict with them will be declined regardless of code quality.

## Ground rules

1. **Evidence over assertion.** If a change claims behaviour ("works on host X", "fixes
   validation"), include the command output or test that demonstrates it. Untested
   claims are documented as unverified, not as done.
2. **No mock production behaviour.** Production paths must not contain fabricated data,
   hardcoded success or placeholder logic. Test fixtures are allowed only inside
   `quality/tests/fixtures/` and clearly labelled.
3. **No secrets, ever.** Never commit tokens, keys, keystores or personal data. The
   secret scanner (`scripts/security/secret_scan.py`) runs in CI and locally.
4. **Respect the public/private boundary.** Do not paste content from the private
   APEX-AI-OS-VAULT repository into this one. Any vault-to-public transfer follows the
   allowlist procedure in `core/security-policy.md` §5 and requires owner review.
5. **Canonical once, generated per host.** Edit canonical sources (`.agents/skills/`,
   `agents/`, `workflows/`, registries). Never hand-edit generated files under
   `catalog/` — CI regenerates them and fails the build if they differ.
6. **Minimal surgical changes.** Change the smallest complete set of files. No drive-by
   refactors.

## Workflow

1. Fork / branch from `main` using a descriptive name (`feat/<topic>`, `fix/<topic>`).
2. Make changes with typed, validated structures (see `quality/schemas/`).
3. Run locally:
   ```bash
   python3 quality/validators/apex_validate.py --all
   python3 -m unittest discover -s quality/tests -t . -v
   python3 tools/catalog-builder/build_catalog.py --repo-root .   # if canonical content changed
   python3 scripts/security/secret_scan.py --repo-root .
   ```
4. Commit with a clear message explaining **what** and **why**.
5. Open a pull request using the PR template. CI must pass: `validate`, `test`,
   `build-catalog` (reproducibility), `security`.
6. New skills/agents/workflows additionally need: completed frontmatter contract,
   provenance statement (original or admitted source), and at least one positive,
   one negative and one boundary case in `quality/evals/`.

## Adding a skill

Use `tools/skill-forge/scaffold_new_skill.py` to create a spec-compliant skeleton, then
fill in the contract sections required by `AGENTS.md` §4.2. Frontmatter must comply with
the current [Agent Skills specification](https://agentskills.io/specification) — only
`name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools` are
permitted; APEX-specific metadata goes inside the `metadata` map under the
`x-apex-*` key namespace.

## Reporting problems

- Security issues: follow [`SECURITY.md`](./SECURITY.md) (do not open a public issue).
- Broken claims / stale docs: open an issue with the `incorrect-claim` template intent —
  stale documentation is treated as a defect, not an annoyance.

## Licence

By contributing you agree your contributions are licensed under the repository
[LICENSE](./LICENSE) (code) and [LICENSE-CONTENT](./LICENSE-CONTENT) (written content),
and that you have the right to contribute any third-party material you include, with
provenance recorded.
