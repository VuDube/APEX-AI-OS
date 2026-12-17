# App Factory Documentation — Reading Order

1. `../README.md` — factory rules and current state.
2. `../templates/kotlin-compose/README.md` — first template contract (ADR-0004).
3. `../verification/release-checklist.md` — the gate list.
4. `quality/schemas/app-manifest.schema.json` — manifest fields.
5. Vault: `signing/README.md`, `signing/recovery-procedure.md`,
   `.github/workflows/signing-bootstrap.yml` — signing path (ADR-0005,
   execution deferred pending authorisation).
6. `workflows/android-app-factory.md` — the pipeline as a bounded workflow.

## What the factory is not

- Not a "make me an app" generator: every app needs a manifest, a real
  source project, passing gates and approvals.
- Not a publisher: publishing runs through `workflows/release-and-rollback.md`
  with an owner approval record.
- Not device-certifying: device claims come only from recorded physical
  runs (see `docs/android/redmi-15c-device-discovery.md`).
