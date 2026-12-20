# Static Marketplace Site

**Status:** **deployed and verified** — GitHub Pages (source: GitHub
Actions) enabled by the owner and `deploy-pages.yml` publishing since
2026-12-19; deployment re-verified 2026-12-20 after the schemas mirror
fix. Live URLs (all verified HTTP 200 on 2026-12-20):

- Site: `https://vudube.github.io/APEX-AI-OS/`
- Catalogue: `https://vudube.github.io/APEX-AI-OS/catalog/catalog.json`
- Schemas (serve every canonical `$id` in `quality/schemas/*.json`):
  `https://vudube.github.io/APEX-AI-OS/schemas/<name>.schema.json`

Tracking: repository issue `pages-enablement` (closed with verification
evidence).

## What it is

A zero-dependency static page rendering the **generated catalogue**:

- `index.html` — semantic, accessible (labels, live region, focus styles),
  mobile-first, restrictive CSP (no inline script/style, no third-party).
- `css/site.css` — system-font dark theme; no webfonts, no external requests.
- `js/app.js` — fetches same-origin `catalog/catalog.json` (+ fallback
  relative path), renders cards with verbatim statuses, search + type/host
  filters. No cookies, no storage, no analytics, no keys.

## Honesty rules encoded in the UI

1. Statuses render **verbatim** from the catalogue (`not_assessed`,
   `schema_validated`, …) — the page never upgrades a status.
2. The page never claims anything is "Installed"; a footer and per-card note
   state that installation happens inside the host.
3. The catalogue is labelled a **static snapshot** with its build commit —
   never presented as a live service (ProductBrief §21.2).
4. All dynamic strings are HTML-escaped; CSP `default-src 'none'` blocks
   external content.

## Files only — no empty scaffolding

`components/` and `pages/` from the target structure are not created until
real split views exist (structure governance rule: no placeholder files).
