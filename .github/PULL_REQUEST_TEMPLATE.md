## Summary

What does this PR change, and why? Link the requirement (REQ-xxx) or issue.

## Changed surfaces

- [ ] Canonical content (`.agents/skills/`, `agents/`, `workflows/`)
- [ ] Schemas / validators / tools
- [ ] Registries (`providers/`, `mcp/`, `connectors/`)
- [ ] CI / workflows
- [ ] Documentation only

## Evidence

Paste exact commands and results (no screenshots of text, please):

```text
$ python3 quality/validators/apex_validate.py --all
0 error(s), 0 warning(s), ...
$ python3 -m unittest discover -s quality/tests -t .
OK (49 tests)
```

## Checklist

- [ ] Canonical sources changed (not generated `catalog/` files by hand)
- [ ] `build_catalog.py --check` passes (catalogue regenerated if inputs changed)
- [ ] New capabilities carry provenance + eval manifest
- [ ] No secrets, no private/vault content, no placeholder markers
- [ ] Statuses use the evidence-policy vocabulary; nothing claims untested integration
- [ ] Third-party Actions (if any) pinned to full commit SHAs
