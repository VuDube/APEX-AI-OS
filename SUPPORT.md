# Support — APEX-AI-OS

## Where to ask

| Need | Channel |
|---|---|
| Usage questions, install help | GitHub Issues with the `question` label |
| Capability defects (validation fails, wrong output) | GitHub Issues, `bug` label |
| Stale or false documentation/status claims | GitHub Issues, `incorrect-claim` label |
| Security reports | **Never in public issues** — see [`SECURITY.md`](./SECURITY.md) |
| Feature / capability proposals | GitHub Issues, `capability-request` label |

## Before opening an issue

1. Run the validators and include their exact output:
   ```bash
   python3 quality/validators/apex_validate.py --all
   python3 -m unittest discover -s quality/tests -t .
   ```
2. State your host (e.g. Antigravity Android 2.41.1, Claude Code <version>) and how you
   installed the capability.
3. Include the capability ID and version from its `SKILL.md` frontmatter or adapter
   manifest.
4. Redact any paths or data you consider private — logs are public.

## What support is not

- We do not debug third-party host applications themselves; report host bugs upstream.
- We do not promise free provider quotas, unlimited Actions minutes or device support
  that has not passed its verification gate. Current verified-support status always
  lives in `catalog/compatibility.json` (generated) and `adapters/<host>/adapter.json`.

## Response expectations

This is a single-maintainer project (owner: @VuDube). Triage is best-effort; nothing
here is a paid support agreement. Issues without validator output or reproduction steps
may be closed after a request for details.
