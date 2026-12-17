# Catalog Builder

`build_catalog.py` regenerates every `catalog/*.json` document from canonical
sources. Properties:

- **Deterministic**: identical tree → identical bytes (sorted iteration, no
  wall-clock fields; `APEX_BUILD_TIMESTAMP` only for labelled release builds).
- **Integrity**: every entry carries `content_sha256` of its source document.
- **Self-verifying**: `--check` exits 1 if regeneration would differ from the
  committed files; `build-catalog.yml` runs it on every push/PR.
- **Provenance**: `catalog/build-manifest.json` lists every input file with its
  SHA-256 and the commit (`GITHUB_SHA` when run in CI).

Rules: never hand-edit `catalog/`; canonical sources live under `.agents/skills/`,
`agents/roles/`, `workflows/`, `adapters/`, and the three registries.
