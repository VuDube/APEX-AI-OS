# Sources — Provenance, Licence Audit and Update Policy

This directory is the boundary between "everything in the world" and
"everything in this repository". Status: **zero imports** — all shipped
content is original to APEX-AI-OS.

## Contents

- `upstream-registry.json` — the 31-entry source inventory from the supplied
  research PDF (ProductBrief §18.1) with truthful audit statuses. Only the
  four primary Android targets were audited at pinned commits (2026-12-16);
  everything else is `pending_audit` with PDF-derived notes marked as such.
- `provenance/` — per-component provenance records (schema:
  `quality/schemas/upstream-source.schema.json` and ProductBrief §18.3).
  Empty: nothing imported yet.
- `licence-audit/` — dated audit records with evidence.
- `update-policy.md` — this file's sibling defining drift handling.

## Admission rule (ADR-0002)

No content enters this repository from an upstream source without: audit at
a pinned commit → licence compatible with the non-commercial filter →
provenance record → secret/privacy scan → owner approval. Concepts may be
independently implemented without import; that is how this foundation was
built.

## Licence-unknown rule

A source without a readable licence (e.g. the Yhoanes plugins repository at
its pinned commit) is treated as all-rights-reserved: reference and link
only, zero byte reuse, until the licence question is resolved with the
upstream author.
