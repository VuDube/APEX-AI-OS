# Android Release Verification — Gate Checklist

Per-gate checks, commands and evidence expectations. The SKILL.md procedure
summarises these; this checklist is the detailed form to walk through during
a verification run.

## Gate 1 — Manifest

- Extract: `aapt2 dump badging <artifact>` (or `aapt` equivalent).
- Record: package, versionName, versionCode, minSdkVersion, targetSdkVersion.
- Compare each value against the release record; a mismatch on any value is
  a FAIL for this gate (record both values).

## Gate 2 — Build provenance

- Locate the build record: CI run URL and identifier, builder host, commit
  identifier.
- Confirm the artifact identifier in the record matches the artifact being
  verified (size and checksum, not just file name).
- No traceable build record means FAIL (provenance gap), not a warning.

## Gate 3 — Debuggable state

- Extract `android:debuggable` from the merged manifest of the release
  artifact.
- Release builds must report false. Anything else, including absence of the
  attribute combined with a debug build type, is a FAIL.

## Gate 4 — ABI packaging

- List packaged ABIs from the artifact (`lib/<abi>/` entries or badging
  output).
- Compare against the declared ABI set in the release record.
- Missing declared ABI: FAIL. Packaged ABI nobody declared: finding, FAIL
  until reconciled by a record.

## Gate 5 — Signature identity

- Run: `apksigner verify --print-certs <artifact>` (or equivalent).
- Compare every printed certificate fingerprint (SHA-256) with the recorded
  inventory, byte-exact, case-normalised.
- Keystore material itself is never read, printed or requested; fingerprints
  and their keystore references are the only accepted evidence.
- If checksums pass but a fingerprint mismatches the inventory: FAIL the
  signature gate with both values side by side. Conflicting evidence is not
  reconciled by the skill; it is held for a human decision.

## Gate 6 — Checksums

- Compute SHA-256 over the artifact and every release asset.
- Compare with recorded checksums byte-exact.
- Any mismatch: FAIL with both values recorded.

## Gate 7 — Release assets

- Enumerate assets from the release record.
- Confirm each exists in the artifact set and passes its checksum.
- Report any missing asset as FAIL naming the exact asset and expected
  location; do not substitute a partial pass.

## Gate 8 — Device evidence

- Applies only when a device-tested claim is present anywhere in the release
  material.
- Locate the recorded run: device identity, date, build identifier, result.
- No recorded backing for a device-tested claim: FAIL (unbacked claim),
  quoted verbatim with its location.

## Tool unavailability

- A gate whose tool is missing is BLOCKED (tool-unavailable), naming the
  tool. BLOCKED is not PASS; the overall verdict cannot be verified while
  any mandatory gate is BLOCKED.

## Verdict rule

- verified: every mandatory gate PASS.
- hold: any gate BLOCKED or conflicting evidence awaiting a human decision.
- reject: any gate FAIL.
- The report always lists every non-PASS gate with its exact missing
  dependency or mismatched value.
