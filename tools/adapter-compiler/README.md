# Adapter Compiler

`compile_adapters.py` consumes canonical skills and `adapters/<host>/adapter.json`
declarations, and emits per-host bundles into a build output directory
(`build/adapters` by default — gitignored, distributed as CI artifacts).

Bundle contents per host:

```
build/adapters/<host>/
├── skills/<skill-id>/...        # byte-identical canonical skill copies
├── INSTALL.md                   # host guidance; path confirmed vs UNCONFIRMED
└── bundle-manifest.json         # file list + SHA-256 + install_path_unconfirmed
```

Honesty rules:

- If `skill_discovery_paths` in adapter.json is empty (path not yet confirmed
  from the host's own documentation), the bundle is flagged
  `install_path_unconfirmed: true` and INSTALL.md instructs verification —
  the compiler never guesses host paths (AGENTS.md §6.1).
- Skill bytes are never modified during compilation; manifest hashes match the
  canonical files, so a host install can be integrity-checked against the
  repository.
