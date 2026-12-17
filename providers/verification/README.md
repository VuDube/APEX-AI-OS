# Provider Verification Procedure

How a provider record earns its place in `providers/catalog.json`.

## Steps

1. **Terms first.** Read the provider's terms, data-retention and training
   policies. Record their URLs in the record (`terms_url`, `data_retention_url`).
   If the data policy is incompatible with the owner's confidentiality
   requirements, stop here — record `unsupported`.
2. **Probe.** Run the verifier with your own key:
   ```bash
   export MY_PROVIDER_KEY=...   # you set this; it is never stored by us
   python3 tools/provider-verifier/verify_provider.py \
     --base-url https://api.provider.example/v1 --key-env MY_PROVIDER_KEY
   ```
   Record the exact result class and timestamp.
3. **Record.** Fill `providers/catalog.json` entry per
   `quality/schemas/provider.schema.json`:
   - `status`: `integration_tested` only when the probe succeeded;
     `unverified` otherwise.
   - `free_tier`: `status` + `limits` + `verified_at` + `source_url`. Unknown
     stays `unknown`/null — never guessed, never "free forever".
   - `last_verified_at`, `verified_by`: your identity and the date.
4. **Schedule re-verification.** Stale verification (per VERSIONS.md policy)
   downgrades status at the next catalogue build note; provider availability
   is volatile by nature.
5. **Privacy gate.** BYOK means your data goes to the provider you chose.
   APEX adds no hidden hop; no key or payload transits this repository.

## What is never stored here

API keys, tokens, account identifiers, request payloads. The verifier reads
the key from your environment, prints only result classes, and writes
nothing.
