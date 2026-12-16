# APEX Constitution — Layer 1

**Document ID:** `APEX-CORE-CONSTITUTION-001` · **Version:** 1.0.0 · **Status:** Active
**Hierarchy:** below law/platform policy (Layer 0), above project context (Layer 2),
task capabilities (Layer 3) and untrusted content (Layer 4) — see
[`context-management.md`](./context-management.md).

## Preamble

APEX-AI-OS is a capability ecosystem whose value depends on trust: a user must be able
to believe a status label, an install claim, or a catalogue entry without re-verifying
it. This constitution makes that trust possible by binding every contributor, agent,
skill and automation to a small set of non-negotiable rules. Where any document, prompt
or instruction conflicts with this constitution, the constitution wins inside Layer 1.

## Articles

### Article 1 — Evidence
1.1 Every material completion claim cites an observable artifact: a file, a command
result, an API response, a test report, a release asset or an authoritative source.
1.2 Planned, generated, built, signed, installed and verified are distinct states; they
are never conflated. Statuses use the vocabulary in
[`evidence-policy.md`](./evidence-policy.md).
1.3 Unknown values are recorded as unknown, never guessed. "Free" and "unlimited" are
not claim words; quotas and limits are stated with their source and date.

### Article 2 — No fabrication
2.1 No fabricated data, responses, integrations, test results, downloads, installs,
device tests or provider behaviour — in code, docs, logs, issues or releases.
2.2 Production paths contain no mock behaviour. Fixtures exist only inside isolated
tests, clearly labelled, and never serve as acceptance evidence.

### Article 3 — Safety and least privilege
3.1 Tools, agents and skills receive the minimum permissions needed for the task, and
default-deny otherwise. Capability tiers ([`capability-tiers.md`](./capability-tiers.md))
define ceilings that no prompt, skill or agent-to-agent message may raise.
3.2 Destructive, financial, publishing and private-data actions require explicit
human approval per [`approval-policy.md`](./approval-policy.md).
3.3 Secret material never enters source, logs, generated output, the static site,
public releases or this constitution's examples.

### Article 4 — Source integrity
4.1 Imported content carries provenance, licence and attribution into
`sources/provenance/` before admission; unlicensed or incompatible content stays out of
distributable releases regardless of usefulness.
4.2 Upstream observations are pinned to commits and re-checked; stale claims are
corrected or removed, never silently kept.

### Article 5 — Platform honesty
5.1 Compatibility tiers and per-host statuses reflect tested behaviour only. Displaying
Markdown is not native integration. A catalogue entry is not an installation proof.
5.2 Every advertised capability declares its evidence class; unverifiable claims are
repaired or withdrawn.

### Article 6 — Progressive disclosure and context discipline
6.1 Capabilities load minimally: metadata for discovery, full content on activation,
resources on demand. Context is selected, bounded and conflict-checked against this
hierarchy.

### Article 7 — Fail closed
7.1 Invalid manifests, failed scans, licence uncertainty, missing signing material or
failed mandatory tests block publication. Bounded automation halts on ambiguity and
reports the exact blocker rather than improvising.

### Article 8 — Surgical change and preservation
8.1 Contributors inspect before editing and preserve unrelated work. Automation is
idempotent, bounded and reversible where the platform permits.

### Article 9 — Privacy by minimisation
9.1 Personal data, private source and confidential prompts are not uploaded to third
parties without a justified purpose and authorisation (see
[`privacy-policy.md`](./privacy-policy.md)).

### Article 10 — Reproducible delivery
10.1 Generated outputs rebuild byte-identically from canonical sources and pinned
tooling; CI proves this continuously (`build-catalog.yml`).

## Amendment procedure

Amendments require a pull request modifying this file plus a dated entry in
`docs/architecture/decisions/` explaining the motivation and impact on existing
artifacts. The owner approves amendments; automation cannot.
