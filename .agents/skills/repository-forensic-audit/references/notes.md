# Repository Forensic Audit — Notes and Register Template

Worked guidance for the findings register this skill produces.

## Register template

```
# Forensic audit — <repo identity>
Scope: <dimensions run> | Sampling: <declared depth> | Date basis: <commit/HEAD>

## Identity
F-1  major    remotes point to <org>/<repo>, stated owner differs ...
              evidence: git remote -v | confidence: high

## Claims check
Claim "runs full test suite in CI"        -> verified (workflow test.yml:12)
Claim "MIT licensed"                      -> verified (LICENSE:1)
Claim "device-tested on Redmi 15C"        -> unverifiable (no recorded run)
```

## Severity calibration

- Blocker: blocks the decision the audit was requested for (unresolvable
  licence state before an import; credential-shaped material in history
  before publishing).
- Major: materially changes what the repository can be trusted for (README
  claims contradicted by workflow reality; unpinned third-party CI steps).
- Minor: hygiene (dead directories, floating dependency ranges).
- Informational: context worth recording, no action implied.

## Secrets-exposure findings — shape only

Correct:  `F-7  blocker  credentials/ directory contains a file matching a
                   private-key PEM header, path .../id_rsa, value not
                   extracted`
Wrong:    reproducing the key, its fingerprint, or a hash of it.

The audit establishes exposure risk; it never becomes a secondary copy of
the secret.

## Sampling declarations — worked example

A 40k-file monorepo. Correct header: "Walked fully: manifests, workflows,
licences, top 2 levels. Sampled: history (last 200 commits + 20 random
earlier), src/ subdirectories (5 of 37, largest first). Untouched:
vendor/." Every finding from a sampled dimension carries confidence:
medium.

## Claims check — worked example

README says "installable via pip, tested on Python 3.9–3.12". Observation:
setup.py present (pip claim plausible after a real install attempt);
workflows test only 3.12 (claim contradicted for 3.9–3.11). Register
records both states with pointers. The audit does not attempt the install
unless the requesting task explicitly included a live check.

## What this audit is not

- Not a code review of the whole tree (quality judgements stay out; the
  register records state, not style).
- Not a remediation plan (follow-on task, own plan, own approval).
- Not a provenance certificate: it lowers risk; only recorded evidence
  chains (sources/, build provenance) raise trust.
