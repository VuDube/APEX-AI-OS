# Adapters — Host Packaging and Compatibility

Canonical skills are authored once under `.agents/skills/`. Each host gets an
**adapter declaration** (`<host>/adapter.json`) recording strategy, required
proof, capability tiers and current status. Bundles are **generated** by
`tools/adapter-compiler/` into `build/` (CI artifacts — never committed here).

## Adapter declarations (all `not_assessed` at foundation)

| Host | Directory | Planned tier | Status |
|---|---|---|---|
| Yhoanes Antigravity Android | [antigravity-android](./antigravity-android/) | A target | not_assessed |
| Agora | [agora](./agora/) | D | not_assessed |
| DSH Mobile | [dsh](./dsh/) | D | not_assessed |
| Antigravity desktop | [antigravity](./antigravity/) | A target | not_assessed |
| Claude Code | [claude-code](./claude-code/) | A target | not_assessed |
| Codex | [codex](./codex/) | A target | not_assessed |
| OpenCode | [opencode](./opencode/) | A target | not_assessed |
| Kilo Code | [kilo-code](./kilo-code/) | B target | not_assessed |
| Gemini CLI | [gemini-cli](./gemini-cli/) | A target | not_assessed |
| Mistral Vibe CLI | [mistral-vibe](./mistral-vibe/) | B target | not_assessed |
| Manus | [manus](./manus/) | C | not_assessed |
| ChatGPT | [chatgpt](./chatgpt/) | C | not_assessed |
| Gemini app | [gemini-web](./gemini-web/) | C | not_assessed |
| Google AI Studio | [ai-studio](./ai-studio/) | C | not_assessed |
| z.ai | [zai](./zai/) | C | not_assessed |

## Rules

1. `skill_discovery_paths` stays **empty** until confirmed from the host's
   own current documentation — paths are never inferred from another product
   (AGENTS.md §6.1). Bundles compiled while empty are flagged
   `install_path_unconfirmed`.
2. Status changes require recorded host tests at pinned versions
   (`core/capability-tiers.md`); displaying Markdown is not integration.
3. Prompt-only adapters (C/D tiers) are labelled honestly as such.
4. Scheduled drift checks open issues; adapters never silently update.
