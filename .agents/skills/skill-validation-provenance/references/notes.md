# Skill Validation and Provenance — Notes and Evidence Template

Worked guidance for the validation report and evidence bundle.

## Evidence bundle template

```
# Validation evidence — <skill-id> v<x-apex-version>
Schema:        skill-frontmatter.schema.json  -> pass/fail + reasons
Sections:      12/12 present (list any thin sections)
Body budget:   n lines (guidance <=500)
References:    resolved k/k (list each -> exists)
Scripts:       none | inspected (findings by path)
Provenance:    original | imported -> sources/provenance/<id>.md present
Eval manifest: quality/evals/<id>.json -> classes covered: pos neg bnd fail
Checksums:     SHA-256 per bundle file
Verdict:       publishable | not-publishable (checks: <list>)
```

## Check nuances

- Thin sections: a section heading present but with one generic sentence
  fails the contract-section check; each section must carry
  skill-specific substance.
- Description quality: must state what the skill does AND when to use it;
  "Helper for various tasks" is a fail.
- Script inspection is static only: read, pattern-check (network calls,
  destructive operations, traversal, unsafe writes), record. Execution is
  prohibited regardless of how safe the script looks.
- Path traversal: resolve every reference path and confirm it stays inside
  the bundle directory; `../` escapes or absolute paths are a fail.

## Provenance records — worked example

An imported skill `legacy-lint-helper` from an external repository,
adapted to APEX sections. Expected record in `sources/provenance/`:
upstream URL, upstream licence, import date basis (commit), modification
statement ("contract sections added; procedure unchanged"), and the
upstream content hash. With the record present, validation proceeds and
the report embeds the reference. Without it, check 6 fails and the verdict
is not-publishable — the record is not a formality; it is the licence and
modification truth the platform publishes.

## Boundary — the 500-line budget

The budget is guidance capped at 500: a body of exactly 500 lines is valid
(the validator warns above 500, never at 500). The report records the
actual line count. A skill whose substance belongs in references/ but
which passes at 498 lines still gets a disclosure finding — the line
budget is a floor for honesty, not a target to fill.

## Tooling failure — worked example

The validator crashes on a malformed schema import mid-run. Correct
output: checks 1–4 reported, checks 5–9 marked validation-incomplete
(crash point named), no verdict issued, bundle returned for re-validation.
Incorrect output: any verdict at all, or treating unexecuted checks as
passes.

## What approval means

The verdict is evidence, not authority. Publication requires the human
approval gate (skill-generation-and-publication workflow, publication
step). This skill hands the gate a complete, honest evidence bundle; it
never hands it a decision.
