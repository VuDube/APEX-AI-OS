# Code Review and Test Planning — Notes and Worked Examples

Detailed guidance for the two artifacts this skill produces, with worked
examples of correct output shape.

## Findings register — severity rules

- **Blocker**: must be resolved before the change can be declared done.
  Includes credential-like strings in the diff, privilege escalation without
  an approval gate, silent exception swallowing on a production path, and
  any simulated success in production code.
- **Major**: correctness or coverage gap that does not immediately break the
  change (missing error handling on a plausible path, an acceptance
  criterion no test can prove).
- **Minor**: clarity, naming, structure. Never block on these; record and
  move on.

Every finding carries: number, severity, file and line, one-line reason, and
where applicable the policy it violates. Zero findings is an explicit
statement in the output, not an empty section.

## Test plan — row shape

Each acceptance criterion maps to one row:

```
AC-1  | release build reports debuggable=false | test_debuggable_false
      | proves: manifest gate on the artifact
      | does not prove: device behaviour
      | status: proven | UNPROVEN (environment: no device runner here)
```

The `does not prove` line is mandatory for every row; it is the honest
boundary of the evidence. A plan with no `does not prove` lines is incomplete
and must be regenerated.

## Worked example — credential in diff

Diff adds `client = Client(api_key="AKIA...")`. Correct finding:

- F-1, blocker, `src/client.py` line 42: credential-like string (AWS access
  key identifier shape) introduced in source; move to environment-provided
  secret, rotate the exposed value.

Never quote the full key in the finding; the shape and location are the
evidence.

## Worked example — unproven coverage

Criterion: "release fails closed when signing config is absent". The
environment has no signing tooling. Correct row: test planned
(`test_missing_signing_fails_closed`), status UNPROVEN (environment), with
the note that CI must run it for the change to be proven. Do not mark it
covered because the test file exists.

## What review cannot prove

- Runtime behaviour on real devices.
- Correctness of external service behaviour (stubs in tests prove wiring,
  not the service).
- Performance claims without recorded measurements.
- The reviewer's authority: this skill produces evidence for a human
  approval gate; it never grants approval itself.
