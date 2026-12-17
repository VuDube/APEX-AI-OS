# Provider Verifier

`verify_provider.py` is the human-operated BYOK probe behind provider records:
it makes **one real HTTPS call** to `{base-url}/models` with your key (env var
only — never an argument, never logged) and classifies the result:
reachable+authorised / auth-failed / quota-limited / unreachable.

Workflow to admit a provider record into `providers/catalog.json`:

1. You accept the provider's terms; run the probe with your key.
2. Record the exact result, timestamp and your verifier identity in the record
   (`status`, `last_verified_at`, `verified_by`, `free_tier.verified_at`).
3. Unknown values stay `unknown`/null — no guessing (ProductBrief §11.1).
4. Re-verify on schedule; stale verification downgrades `status`.

Exit codes: `0` reachable+authorised · `3` auth failure · `4` quota/blocked ·
`5` unreachable · `2` usage error.

The catalogue ships with zero provider entries: none are verified yet, and the
BYOK-only decision (ADR-0003) means this project never holds or routes keys.
