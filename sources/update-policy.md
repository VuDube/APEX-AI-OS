# Upstream Update Policy

**Version:** 1.0.0 · **Implements:** ProductBrief §21.1, §12.4

1. **Registry is truth.** Every consumed/observed upstream has an entry in
   `upstream-registry.json` with its pinned commit. Unregistered upstreams
   are not consumed.
2. **Drift detection.** Scheduled (periodic, timestamped — not continuous)
   checks compare upstream HEAD to pins. Drift opens an issue via
   `workflows/upstream-update-review.md`; nothing auto-merges.
3. **Re-pin discipline.** Changing a pin requires: diff-impact assessment,
   licence re-check at the new ref, and owner-approved review.
4. **Stale claims.** Documentation referencing an upstream fact carries the
   pin date; when the pin moves, the docs move in the same PR or get a
   staleness flag.
5. **Failure honesty.** A failed upstream check is reported with the exact
   error and last-known state; a missing check is never shown as green.
