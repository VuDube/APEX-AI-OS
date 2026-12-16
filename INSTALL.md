# INSTALL — APEX-AI-OS

How to obtain, validate and install APEX-AI-OS capabilities. Status honesty: the
install steps for each host below are generated from the adapter declarations and have
**not** been execution-tested on every host yet — per-host verification status lives in
`adapters/<host>/adapter.json` (`status` field) and `catalog/compatibility.json`.

## 1. Clone or download

```bash
git clone https://github.com/VuDube/APEX-AI-OS.git
cd APEX-AI-OS
```

Requires: Python 3.9+ (standard library only) for validation and tooling. No other
runtime dependencies for the core machinery.

## 2. Validate before trusting

```bash
python3 quality/validators/apex_validate.py --all
python3 -m unittest discover -s quality/tests -t .
```

Both must exit 0. If they do not, the checkout is broken — do not install from it.

## 3. Install a capability into a host

Canonical skills live in `.agents/skills/<skill-id>/`. Each Agent-Skills-compatible host
reads skill directories; the adapter layer packages and documents the differences.

### Generic Agent Skills hosts (Antigravity, Claude Code, Codex, OpenCode, Kilo Code,
### Gemini CLI, Mistral Vibe CLI)

1. Identify your host's skill discovery path from `adapters/<host>/adapter.json`
   (`skill_discovery_paths`) and its official documentation. Never copy a path from one
   host to another.
2. Copy the skill directory (or the bundle produced by
   `tools/adapter-compiler/compile_adapters.py --out build/adapters`) into the host
   path.
3. Confirm installation **inside the host** — a file copy is not an installation.
   Check the host's skill list/UI for the skill name.
4. Run one representative activation and compare against the skill's expected output
   contract.

Until an adapter's `status` is `integration_tested`, treat these steps as documented
procedure, not verified compatibility.

### Android hosts (Yhoanes Antigravity Android, Agora, DSH)

- No OTA package for these hosts exists yet (`android-ota/` schema is DRAFT pending
  validation against the pinned app version). Install paths are documented in
  `adapters/<host>/adapter.json` as reference only.
- Do not sideload anything from this project to a device; the app factory has produced
  no APK in this release (Phase 8 pending).

### Static marketplace

Once GitHub Pages is enabled, `https://vudube.github.io/APEX-AI-OS/` serves the
generated catalogue. The site is static; it never accepts keys and never performs
installation by itself — it links to the steps above.

## 4. Configure model access (BYOK)

This project ships no keys and no router. Configure your chosen host with your own
provider credentials using `providers/documentation/byok-guide.md`. Verify a provider
yourself with `tools/provider-verifier/verify_provider.py` before relying on it.

## 5. Uninstall

- Remove the skill directory from the host's skill path; confirm disappearance from the
  host's skill list.
- No system services, daemons or background processes are installed by this project —
  nothing else to stop.

## 6. Rollback

Every capability is a plain directory; restore a previous copy of the directory (or pin
a previous release tag of this repository). The catalogue records integrity hashes in
`catalog/build-manifest.json` so you can confirm what changed between checkouts.
