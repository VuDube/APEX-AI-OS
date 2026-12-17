# Skill Forge

The controlled pipeline for creating, reviewing and publishing skills
(ProductBrief §7.4). This directory contains the enforcement tooling; the
pipeline itself is documented as a workflow in `workflows/skill-generation-and-publication.md`.

## Contents

- `scaffold_new_skill.py` — creates a schema-compliant skeleton, refuses
  overwrites, enforces naming and description limits.

## Pipeline stages (each has an exit gate)

1. Capture request + intended host → recorded in the issue/PR description.
2. Essential questions only; everything else recorded as assumptions-with-labels.
3. Duplicate search against `catalog/skills.json`.
4. Authoritative references identified with licences.
5. Scope, exclusions, prerequisites, threat model declared in SKILL.md contract.
6. Generate SKILL.md + required resources only (no speculative files).
7. Platform metadata separately (adapter layer), never invented frontmatter keys.
8. Eval cases: positive, negative, boundary, failure → `quality/evals/<skill>.json`.
9. Validate: `apex_validate.py --skills --placeholders`.
10. Test scripts locally; real-tool runs recorded; doubles labelled.
11. Adapters compiled for chosen targets (`compile_adapters.py`).
12. Review report + proposed version in the PR.
13. Human approval before merge to `main`.
14. Publication: immutable versioned package + catalogue regeneration in CI.

Stage 14 executes only when all prior gates pass (fail-closed).
