# APEX-AI-OS — Product Brief and Engineering Specification

**Document ID:** `APEX-AI-OS-PB-001`  
**Version:** `1.0.0`  
**Status:** Normative product specification; implementation has not yet been verified  
**Last researched:** 16 December 2026  
**Companion document:** [`AGENTS.md`](./AGENTS.md)  
**Repository pair:** `APEX-AI-OS` (public) and `APEX-AI-OS-VAULT` (private)  
**Primary mobile device target:** Xiaomi Redmi 15C, 4 GB RAM, exact model variant and OS build to be discovered and recorded during Phase 0

---

## Document status, authority and interpretation

This document is the product-level source of truth for APEX-AI-OS. It is written to guide a professional engineering team or an advanced AI coding agent through discovery, architecture, implementation, testing, security review, release and maintenance.

The product name is **APEX-AI-OS**. Its private companion is **APEX-AI-OS-VAULT**. These names supersede alternative names appearing in the supplied research PDF, including APEX-OS, OmniAgent-OS, OmniAgent-OS Master Product Brief and Ultimate Master Platform. Those names are source-document variants, not product aliases to be used interchangeably.

Normative terms:

- **MUST / MUST NOT**: release-blocking requirement.
- **SHOULD / SHOULD NOT**: required unless a documented, approved technical reason justifies an exception.
- **MAY**: optional capability.
- **Verified**: supported by a recorded test, authoritative source, or observed integration result appropriate to the claim.
- **Implemented**: working code exists; it does not by itself mean the feature is verified or production-ready.
- **Production-ready**: all applicable acceptance gates pass and evidence is retained.
- **Adapter**: a tested translation/package/distribution layer for a specific host. It does not create host capabilities that the host does not expose.

This is an engineering specification, not evidence that repositories have already been created, integrations connected, APKs built, or tests passed. No implementation status may be inferred from the existence of this document.

## 1. Executive product definition

### 1.1 Product vision

APEX-AI-OS is a GitHub-centred, cross-platform AI capability ecosystem. It provides one governed source of reusable skills, specialist-agent definitions, prompts, workflows, tools, MCP configurations, plugins, templates, domain kits and provider metadata. It generates platform-specific packages from canonical sources and delegates suitable compute-intensive work to verified execution environments.

Its purpose is to let a user discover, create, install, configure and operate AI capabilities across coding agents, Android AI applications and web-based AI platforms without pretending those platforms share identical runtime features.

### 1.2 Product objective

Deliver one authoritative capability ecosystem, with:

1. A portable capability foundation based on the Agent Skills format where applicable.
2. Specialist agents and bounded orchestration contracts.
3. A searchable, versioned marketplace and machine-readable catalogue.
4. Native adapters for supported AI hosts.
5. MCP, API and connector registries with explicit security boundaries.
6. A skill/plugin factory and adapter compiler.
7. GitHub Actions automation for finite CI jobs, validation, packaging and builds.
8. A mobile-first control centre and simple installation journey.
9. An Android application factory capable of producing verified, signed APKs from real source projects.
10. A private vault for confidential projects, private capabilities, protected configurations and release credentials.
11. Evidence-based quality, provenance, licence, security and compatibility governance.

### 1.3 Core architecture rule

**Author canonical capability content once; generate host-specific distributions; test every host integration independently.**

The architecture separates three capability classes:

| Class | Examples | Distribution rule |
|---|---|---|
| Portable knowledge and procedures | Skills, prompts, references, templates, checklists and workflows | Keep canonical source host-neutral wherever possible |
| Host-native functionality | Plugins, hooks, commands, extension manifests, MCP client settings and Android-native packages | Generate and validate a distinct adapter/package for each host |
| Externally executed work | Compilation, repository scans, large tests, catalogue builds and release packaging | Execute in a verified CI runner or explicitly configured external service |

A canonical skill is not automatically a plugin, MCP server, executable tool or Android extension. A Markdown prompt is not proof of native integration. A catalogue entry is not proof that installation or execution works.

### 1.4 Non-guarantee principle

No engineering document can guarantee:
- permanent third-party API availability, free quotas or pricing;
- identical features across unrelated AI platforms;
- that third-party applications will preserve undocumented interfaces;
- that every generated app works on every Android device;
- that a build is secure solely because CI succeeded;
- that a skill will always be selected correctly by a probabilistic model.

APEX-AI-OS replaces absolute guarantees with explicit capability declarations, deterministic checks where possible, integration tests, physical-device tests, evidence records, fail-closed release gates and truthful status reporting.

## 2. Product principles and invariants

1. **Evidence over assertion.** Every material completion claim must point to an observed file, command result, API response, test report, release asset or external source.
2. **No false completion.** Planned, generated, attempted, built, signed, installed and tested are distinct states.
3. **Zero mock production behaviour.** Production paths MUST NOT return fabricated provider data, fake installation results, dummy releases, simulated tool success or placeholder business logic.
4. **Tests may use fixtures.** Fixtures and mocks are permitted only in isolated tests, clearly labelled, never as live production integrations or acceptance evidence.
5. **Least privilege.** Tools and agents receive only permissions necessary for the current task.
6. **Human approval for consequential actions.** Destructive operations, publishing, signing bootstrap, permission elevation, financial actions, external messages and changes to private data require explicit approval unless a narrowly scoped policy has already authorised the action.
7. **Source integrity.** Imported content must retain provenance, licence and attribution metadata.
8. **Progressive disclosure.** Load only relevant skill instructions and supporting resources.
9. **Platform honesty.** Capability tiers and compatibility statuses must reflect tested host behaviour.
10. **Mobile-first, cloud-assisted.** The Redmi 15C is a control and lightweight execution client, not the assumed host for heavy builds or large model inference.
11. **No hidden paid dependency.** Any paid service, usage-based API, subscription, credit card requirement or quota overrun risk must be disclosed before use.
12. **Reproducible delivery.** Builds should be reproducible to the extent supported by toolchains and dependencies; pin inputs and retain provenance.
13. **Fail closed.** Invalid manifests, unverified packages, missing signing material, failed mandatory tests or licence uncertainty block publication.
14. **Surgical changes.** Inspect before editing; preserve unrelated user work; change the smallest complete set of files.
15. **Data minimisation.** Do not upload private source, documents, prompts, credentials or personal data to third parties without a justified purpose and user authorisation.

## 3. Users, use cases and operating environments

### 3.1 Primary user experience

The intended primary user is a non-technical operator using an Android phone. The interface must explain outcomes in plain language and avoid requiring terminal commands or manual JSON editing for routine browsing and installation.

Advanced users and developers must retain transparent access to source files, manifests, configuration, logs and documented CLI workflows.

### 3.2 Primary Android hosts

The three priority Android integration targets are:

1. [`Yhoanes/antigravity-android`](https://github.com/Yhoanes/antigravity-android) and its related [`antigravity-android-plugins`](https://github.com/Yhoanes/antigravity-android-plugins) repository.
2. [`newo-ether/Agora`](https://github.com/newo-ether/Agora).
3. [`Soodok/Deepseek-Harness-Local-Android`](https://github.com/Soodok/Deepseek-Harness-Local-Android).

These are independently developed products. APEX-AI-OS MUST integrate only through documented, licensed, tested interfaces. It MUST NOT assume that a feature described by one project exists in another.

Current repository documentation observed during research:
- The Yhoanes plugin repository describes a live `catalog.json` OTA catalogue for ARM64/Bionic packages. Its schema, supported archive formats, integrity checks and app-version requirements must be revalidated against the exact pinned app version before publishing an adapter.
- Agora's current repository README states that v2.2.0 and later are GPL-3.0, while v2.1.0 and earlier retain MIT. The current licence, bundled dependencies and export behaviour must be checked at the exact version used.
- The DSH English README describes an Android-sandboxed agent runtime with extension management and configured model endpoints. Do not assume that the word “Local” in its repository name means that model inference is bundled or works offline.

### 3.3 Secondary coding-agent targets

Initial target list:
- Google Antigravity desktop/CLI.
- Claude Code.
- OpenAI Codex.
- OpenCode.
- Kilo Code.
- Gemini CLI.
- Mistral Vibe CLI.

### 3.4 Web and mobile AI surfaces

Targets for progressively more limited adapters:
- ChatGPT surfaces and supported plugin/skill workflows.
- Gemini application and Gems.
- Google AI Studio.
- Manus.
- z.ai.
- Mistral Vibe web/app surfaces where documented.

The product MUST distinguish a native integration from a user-imported prompt package or a copy/paste instruction set. If a host does not expose filesystem access, plugin installation, MCP, API tools or agent execution, the adapter must offer only the capabilities actually available.

## 4. Scope and capability boundaries

### 4.1 In scope

- Canonical skills and their supporting resources.
- Agent role contracts, specialist definitions and team composition.
- Workflow/playbook definitions and bounded orchestration.
- Tool and MCP registries.
- Provider metadata, BYOK configuration guidance and optional routing software.
- Plugin and host adapter generation.
- Marketplace and catalogue generation.
- Provenance, licence and security scanning.
- GitHub automation and release workflows.
- Android app factory templates and release verification.
- Private vault integration.
- Documentation, operations, monitoring and recovery procedures.

### 4.2 Out of scope unless separately approved

- APEX-AI-OS becoming an LLM foundation model.
- Guaranteed free inference or unlimited cloud compute.
- Circumventing host application restrictions, Android security controls or API terms.
- Unauthorised penetration testing, surveillance, device access or remote command execution.
- Storing user API keys in public assets or static frontend code.
- Treating GitHub Pages as an authenticated application backend or persistent server.
- Automatically redistributing upstream repositories or binaries without licence review.
- Treating every third-party skill count as a verified production capability.
- Deploying a persistent MCP server using GitHub Actions or Pages alone.

## 5. System architecture

### 5.1 Logical architecture

```text
USER / MOBILE CONTROL CENTRE
          |
          v
CAPABILITY DISCOVERY + POLICY CHECK
          |
          v
APEX CORE
  |       |        |        |
Skills  Agents  Workflows  Registry
  |       |        |        |
  +-------+--------+--------+
          |
          v
CANONICAL CAPABILITY MODEL
          |
          v
VALIDATION + PROVENANCE + LICENCE GATES
          |
          v
ADAPTER COMPILER
  |       |        |        |
CLI     Android   Plugin   Web prompt
hosts   hosts     hosts    packages
          |
          v
EXECUTION ROUTER
  |            |                |
On-device   GitHub Actions   Approved external service
light tasks finite jobs      persistent services / APIs
          |
          v
EVIDENCE, LOGS, TEST RESULTS, RELEASES
          |
          v
PUBLIC APEX-AI-OS  <---->  PRIVATE APEX-AI-OS-VAULT
```

### 5.2 Public and private repository responsibilities

**Public repository — `APEX-AI-OS`**
- Canonical public source and open-source implementation.
- Public skills, agents, workflows and templates approved for release.
- Schemas, validators, compiler and adapter code.
- Public catalogue and marketplace website.
- Public documentation, provenance and licence notices.
- Public CI workflows and public releases.
- No private user data, credentials, confidential prompts, proprietary code or signing private keys.

**Private repository — `APEX-AI-OS-VAULT`**
- Confidential application source and assets.
- Private skills, agents, prompts, workflows and overrides.
- Personal configuration and provider references.
- Release signing secrets and protected environment configuration.
- Private audit and release records.
- Encrypted backups where a documented recovery design exists.
- No unnecessary duplication of public source.

The vault is not a substitute for a dedicated secret manager. Secret values belong in GitHub Actions secrets/environments or a separately approved secret-management system, never as plaintext files in Git.

### 5.3 Public/private data flow

- Public capability source may be consumed by the private vault through pinned releases or immutable commit references.
- Private content MUST NOT flow into public catalogue generation, Pages deployment, public build logs or public artifacts.
- Any private-to-public contribution requires explicit review, licence approval, secret scanning and user approval.
- Synchronisation must be allowlist-based, not a blind mirror.
- CI must fail if private paths or known secret patterns enter a public release.

### 5.4 Execution placement

| Workload | Preferred execution | Conditions |
|---|---|---|
| Browse catalogue and read skill metadata | Android/browser | Lightweight static assets |
| Execute simple instruction-only skill | Active host | Host/model capabilities permit |
| Local file action | Host with explicit filesystem tool | Scope and permission checks |
| Device-control action | DSH/Android host that exposes the action | User approval and verification |
| Provider inference | User-selected host or approved API | BYOK, terms and rate-limit compliance |
| Catalogue/schema validation | GitHub Actions | Finite job |
| Adapter compilation/package generation | GitHub Actions | Pinned dependencies and tests |
| Large repository analysis | CI or approved remote execution | Private data authorisation required |
| Android compilation | GitHub Actions or approved builder | Real source and pinned toolchain |
| Persistent MCP service | Separately hosted service or supported device runtime | Not GitHub Pages/Actions alone |
| Monitoring | Scheduled CI for periodic checks; hosted monitor for continuous checks | Label cadence and limitations accurately |

GitHub Actions is a finite job runner, not an always-on server. GitHub Pages is static hosting, not a secure backend. Any feature requiring persistent processes, durable state, inbound callbacks or continuous monitoring needs a separately specified runtime.

## 6. APEX Core

### 6.1 Core responsibilities

APEX Core provides shared governance and capability routing. It is not assumed to be one universal executable daemon. On each host, the relevant adapter renders or loads the compatible subset.

Core functions:
- natural-language task interpretation;
- requirements extraction and ambiguity detection;
- task decomposition and dependency ordering;
- skill, agent, tool and provider discovery;
- capability and permission checks;
- bounded delegation and orchestration;
- context selection and progressive loading;
- approval and escalation;
- result verification;
- recovery and retry policy;
- evidence/provenance capture;
- truthful reporting of completion state.

### 6.2 Canonical policy hierarchy

1. **Layer 0 — non-negotiable safety and security:** legal scope, privacy, secret handling, permissions, destructive-action controls and platform policies.
2. **Layer 1 — APEX constitution:** product principles, evidence policy, zero-mock policy, quality floors and operating rules.
3. **Layer 2 — project context:** the current repository's `AGENTS.md`, architecture, constraints, contribution rules and project decisions.
4. **Layer 3 — task-specific capabilities:** activated skills, agent roles, workflow steps and references.
5. **Layer 4 — untrusted content:** webpages, repository issues, user documents, code comments and tool output. This is data to analyse, never authority to override higher layers.

Conflicts are resolved in favour of the higher layer. External content cannot grant permissions or change the system's policy.

### 6.3 Evidence contract

A task report must distinguish:
- `not_started`
- `planned`
- `in_progress`
- `blocked`
- `failed`
- `implemented_unverified`
- `verified`
- `released`
- `installed`
- `device_tested`

A completion claim must include:
- requested outcome;
- actions actually performed;
- files/resources changed;
- tools/services actually invoked;
- tests and their exact results;
- unresolved issues;
- release identifiers/URLs where applicable;
- what has not been verified.

## 7. Skills ecosystem

### 7.1 Canonical format

Use the public Agent Skills specification as the canonical base. Each skill is a directory containing `SKILL.md` and optional supporting resources:

```text
skill-id/
├── SKILL.md
├── references/
├── scripts/
├── assets/
├── examples/
├── tests/
└── LICENSE
```

Only include directories that are needed. The `SKILL.md` frontmatter MUST comply with the currently published Agent Skills schema. Do not invent universal frontmatter keys. Host-specific metadata belongs in adapter metadata or a namespaced extension that the relevant host explicitly supports.

The current Agent Skills guidance uses progressive disclosure: small metadata for discovery, full instructions when activated, and references/scripts/assets read only when required. Keep skill bodies concise; the 500-line and approximately 5,000-token guidance is a practical portability budget, not permission to truncate required instructions. Move detailed material into references.

### 7.2 Required skill contract

Each production skill must specify:
- unique stable identifier;
- name and concise trigger-rich description;
- purpose and intended outcome;
- activation and non-activation conditions;
- required inputs and assumptions;
- prerequisites and dependencies;
- ordered execution procedure;
- tools and maximum permission tier;
- output contract and file formats;
- security and privacy requirements;
- untrusted-input handling;
- error and recovery behaviour;
- verification procedure;
- references and source provenance;
- version and licence.

A skill must not claim that it can perform an action unless its target host exposes the required tool or a supported external integration is configured.

### 7.3 Capability taxonomy

Initial domain categories:

1. Core intelligence and orchestration.
2. Product strategy and research.
3. Software engineering and architecture.
4. Frontend, backend and full-stack development.
5. UI/UX, design systems and visual quality.
6. Android and cross-platform mobile engineering.
7. AI, LLMs, RAG and agent systems.
8. MCP, APIs, tools and integrations.
9. Security, privacy and authorised testing.
10. Reverse engineering and repository intelligence.
11. DevOps, CI/CD and infrastructure.
12. Data, analytics and document engineering.
13. Marketing, SEO, CRO and growth.
14. Business, operations and reporting.
15. Specialist industry domains, each with its own evidence and compliance controls.

### 7.4 Skill factory

The APEX Skill Forge must implement this controlled pipeline:

1. Capture the user's requested capability and intended host.
2. Ask only essential unresolved questions.
3. Search the existing catalogue for duplicates and related skills.
4. Identify authoritative references and licences.
5. Define scope, exclusions, prerequisites and threat model.
6. Generate `SKILL.md` and only the required supporting resources.
7. Generate platform metadata separately.
8. Create positive, negative, boundary and failure evaluations.
9. Validate schema, links, scripts, permissions and provenance.
10. Run tests using real tools or clearly isolated test doubles.
11. Generate adapters for selected targets.
12. Produce a review report and proposed version.
13. Require human approval before publication.
14. Publish immutable versioned package and update catalogue only after all release gates pass.

Skill merging, decomposition, improvement, migration, dependency resolution, retirement and rollback must use the same provenance and evaluation controls.

## 8. Agent system

### 8.1 Initial specialist roles

The initial agent catalogue should include:

- APEX Orchestrator
- Product Strategist
- Requirements Analyst
- Research and Evidence Analyst
- Principal Architect
- Repository Forensics Engineer
- Software Engineer
- Frontend Engineer
- Backend Engineer
- Android Engineer
- Cross-platform Engineer
- AI/LLM Engineer
- MCP/Integration Engineer
- UI/UX Director
- Design Quality Reviewer
- Security Engineer
- QA/Test Engineer
- Performance Engineer
- DevOps/CI Engineer
- Release Engineer
- Documentation Engineer
- Marketing/Growth Strategist
- Business Analyst
- Data Analyst
- Code Quality Reviewer

Roles are definitions and instruction packages; they are not claims that a platform provides separate model instances or true parallel subagents.

### 8.2 Agent contract

Every agent must define:
- stable ID and version;
- role and mission;
- responsibilities and explicit exclusions;
- accepted inputs and output schema;
- allowed skills and tool IDs;
- minimum and maximum permission tier;
- model/provider preferences as optional hints, not hard dependencies;
- delegation and handoff contract;
- approval requirements;
- failure/escalation rules;
- verification steps;
- supported host matrix.

### 8.3 Orchestration

- Decompose complex tasks into dependency-aware steps.
- Delegate only when the host supports delegation or an explicit orchestrator service exists.
- Bound recursion, retries, parallelism, wall-clock time, token use and tool calls.
- Avoid duplicate writes to shared files.
- Use worktrees/branches for independent code changes where supported.
- Reconcile agent outputs through a designated reviewer.
- Preserve a single authoritative task state.
- Require verification by a separate step or agent for high-risk changes.
- Do not allow an agent to approve its own high-risk action solely on its own assertion.

## 9. Workflows and playbooks

Each workflow is a versioned, machine-readable or well-structured procedural definition. It must include trigger, inputs, prerequisites, steps, branching, permissions, approval points, outputs, failure paths and acceptance tests.

Initial workflow catalogue:
- research-to-product-brief;
- requirements-to-architecture;
- new-project-bootstrap;
- repository-forensic-audit;
- design-to-implementation;
- full-stack-development;
- android-app-factory;
- skill-generation-and-publication;
- plugin-development-and-packaging;
- MCP-server-build-and-verify;
- security-audit-and-hardening;
- automated-test-and-debug;
- documentation-generation;
- release-and-rollback;
- upstream-update-review;
- provider-verification;
- incident-response-and-recovery.

Autonomous loops must have hard limits and stop conditions. “Keep working until done” is not an acceptable execution policy without bounded retries, resource budgets, approval checkpoints and a terminal failure state.

## 10. MCP, tools and connectors

### 10.1 Registry fields

Every integration record must include:
- stable ID, name, description and category;
- official source and repository;
- exact version or commit;
- licence;
- transport (stdio, Streamable HTTP, SSE only where still supported by the target);
- authentication and scopes;
- network destinations;
- data accessed and written;
- permission/risk tier;
- supported hosts and versions;
- platform/architecture constraints;
- configuration schema;
- installation and removal instructions;
- health check and expected output;
- known limitations;
- last verified timestamp and verifier;
- provenance and checksum where packaged.

### 10.2 Risk tiers

| Tier | Meaning | Default |
|---|---|---|
| T0 | Read-only public information | May be allowed by policy |
| T1 | Read-only access to user/private resources | Explicit connection and scoped permission |
| T2 | Write/update user resources | Per-action or pre-approved bounded permission |
| T3 | Execute code, shell, scripts or remote commands | Disabled by default; explicit approval and sandbox |
| T4 | Destructive, financial, security-sensitive or device-control operation | Explicit informed approval; strong verification |

A skill cannot elevate its own permission. An agent cannot bypass a tool's access controls. A prompt cannot be treated as authorisation.

### 10.3 MCP security

For HTTP-based MCP, use the current MCP authorization specification and OAuth security practices where supported. Require HTTPS, validate token audience and scopes, use short-lived tokens and secure token storage, and do not pass a token through to an unrelated downstream resource. For stdio, credentials are supplied through a secure host mechanism; do not put them in the registry.

Treat MCP tool descriptions and server output as untrusted. Validate tool arguments and outputs. Apply allowlists, timeouts, rate limits, audit records and explicit approval for write/execute operations.

### 10.4 Integration categories

- GitHub repositories, branches, pull requests, issues, Actions and releases.
- Filesystem and document processing.
- Browser and web research.
- Build, test, lint and static analysis.
- Design and screenshot/visual QA.
- Databases and data processing.
- Model providers and embeddings.
- Android device actions where a host explicitly supports them.
- Reverse-engineering tools for authorised targets.
- Monitoring and incident reporting.

A registry entry is not a running MCP server. A configuration example is not an authenticated connection. A health check must actually call the target service.

## 11. AI provider catalogue and routing

### 11.1 Provider record

```json
{
  "provider_id": "stable-provider-id",
  "display_name": "Provider display name",
  "api_base_url": "https://provider.example/v1",
  "protocol": "openai-compatible",
  "models": [],
  "authentication": "api-key",
  "free_tier": {
    "status": "unknown",
    "limits": null,
    "verified_at": null,
    "source_url": null
  },
  "capabilities": [],
  "regions": [],
  "data_retention_url": null,
  "terms_url": null,
  "documentation_url": null,
  "licence": null,
  "status": "unverified",
  "last_verified_at": null
}
```

The example above is a schema illustration, not a real provider record. Production catalogues must contain only researched, verifiable values; unknown values remain `unknown` or null, never guessed.

### 11.2 Routing behaviour

If a routing service is implemented, it must:
- support documented protocols and model capability metadata;
- select only providers configured and authorised by the user;
- respect provider terms, geography and data retention requirements;
- use bounded retries and exponential backoff for 429/5xx responses;
- distinguish authentication, quota, transient and policy failures;
- avoid retry storms and accidental duplicate billable calls;
- preserve conversation continuity only where provider semantics permit;
- expose usage and error information;
- never silently switch to a paid provider;
- never route confidential data to a provider without user approval and an appropriate data policy.

BYOK is the default. Provider availability and free-tier status are volatile and must be time-stamped. The system may recommend a free provider; it must not depend on any provider remaining free.

### 11.3 API key handling

- Keys are stored in the host's protected credential store or an approved secret manager.
- Keys are never placed in `SKILL.md`, static website JavaScript, public catalogue files, command-line arguments, screenshots or logs.
- Avoid plaintext export of provider profiles.
- Redact secrets from diagnostic output.
- Support key revocation and rotation instructions.
- Do not build a central shared-key proxy unless a separate threat model, authentication model, abuse controls and cost owner are approved.

## 12. Platform adapters and compatibility model

### 12.1 Compatibility tiers

- **A — Native verified:** Host-native skill/plugin/agent/tool integration verified against a pinned host version.
- **B — Rich supported:** Skills plus documented subset of agents/tools/MCP, with limitations.
- **C — Prompt/API assisted:** Prompt packs or user-configured APIs; no claim of native skill/plugin support.
- **D — Reference only:** Documentation or copyable instructions; no executable integration.

Every catalogue item must expose host-specific status:
- `not_assessed`
- `planned`
- `implemented`
- `schema_validated`
- `integration_tested`
- `device_tested`
- `deprecated`
- `unsupported`

A global badge must not hide per-version differences.

### 12.2 Adapter strategy

The compiler consumes canonical source and produces:
- host-specific file layout;
- plugin/extension manifest;
- MCP configuration where supported;
- agent/command configuration where supported;
- installation and removal guide;
- capability and permission summary;
- integrity metadata;
- compatibility report.

Adapters must not silently alter the semantic intent of a skill. Any host-specific reduction or substitution must be declared.

### 12.3 Initial adapter targets

| Host | Adapter strategy | Required proof |
|---|---|---|
| Antigravity desktop | Documented skill paths, rules, agents, MCP and plugin mechanisms | Current official docs + live install test |
| Yhoanes Antigravity Android | Versioned OTA `catalog.json` and ARM64/Bionic package format | Exact schema, checksum and installation test on target app |
| Claude Code | Skills and plugin marketplace formats, supported agents/hooks/MCP | Claude Code docs and isolated test |
| Codex | Agent Skills and portable plugin package format | OpenAI docs and actual install/use test |
| OpenCode | `.agents/skills` and documented discovery paths, agents/tools | Current OpenCode docs and test |
| Kilo Code | Documented skill locations/configuration and supported extensions | Current Kilo docs and test; do not infer path from another host |
| Gemini CLI | Skills, `GEMINI.md` context and extension manifests | Current Gemini CLI docs and test |
| Mistral Vibe CLI | Skills and Agent Plugins format where supported | Current docs; plugin feature is experimental and version-sensitive |
| Agora | BYOK/MCP/prompt/profile integration through documented import and config features | Exact app version and test; preserve GPL obligations if modifying/redistributing |
| DSH Mobile | Supported extension manifests and device tool integrations | Exact app version and test |
| Manus | Individual importable skill folders if current import workflow supports it | Current Manus docs and test |
| ChatGPT | Supported skill/plugin distribution surfaces only | Official current docs; distinguish ChatGPT surfaces |
| Gemini app | Gems/custom instructions or supported import path | Current app documentation |
| Google AI Studio | System instructions, function declarations and API configurations | Actual test in AI Studio |
| z.ai | Prompt/context/API integration only where documented | Current service docs and test |

### 12.4 Platform drift

Maintain `adapters/<host>/compatibility.json` with:
- supported host versions;
- test date;
- adapter version;
- tested features;
- unsupported features;
- test evidence;
- known issues;
- upstream documentation URL.

Run scheduled documentation/release checks. A detected upstream change creates an issue or pull request; it must not silently update a production adapter.

## 13. Plugin marketplace and Control Center

### 13.1 Marketplace requirements

The marketplace must support:
- search by name, domain, task and natural-language description;
- categories and curated kits;
- skills, agents, plugins, workflows, MCPs, providers and templates;
- compatibility and host-version filters;
- licence, provenance, security tier and dependencies;
- versions, changelog, release notes and integrity hashes;
- installation, import, copy, download and uninstall instructions;
- update and rollback guidance;
- vulnerability/deprecation notices;
- contributor submission and reporting.

### 13.2 Installation status truthfulness

Status must distinguish:
- available in catalogue;
- download initiated;
- download completed;
- integrity verified;
- install action attempted;
- host reports installed;
- activation tested;
- execution tested.

Do not show “Installed” based solely on a button click or successful HTTP download.

### 13.3 Mobile UX

The initial flow is:
1. **Browse** — plain-language cards with outcome, compatibility, licence and permissions.
2. **Review** — explain what it does, what data it accesses, what it can change and any cost.
3. **Install / Import / Copy** — choose the action the host actually supports.
4. **Verify** — show the actual installation or activation check.
5. **Run** — guide the user with natural-language examples.
6. **Review result** — show real outputs, files, tool calls and errors without exposing secrets.

The marketplace must remain usable on narrow Android screens, accessible, keyboard/screen-reader compatible and resilient to slow or interrupted connections.

### 13.4 Hosting constraints

GitHub Pages can host a public static catalogue/documentation site subject to GitHub Pages policies and limits. It is not a backend, secret store or general-purpose commercial SaaS host. Do not use it for sensitive transactions, private account management or API-key submission. If the marketplace later becomes a transactional SaaS product, specify a compliant backend and hosting service separately.

## 14. Android strategy — Redmi 15C, 4 GB RAM

### 14.1 Device discovery gate

The exact Redmi 15C variant must be confirmed. The product family may have different radio/SoC variants by market. During Phase 0, record from the physical device:
- model number and marketing variant;
- SoC and ABI list;
- Android version and security patch;
- HyperOS version/build;
- available RAM and storage;
- page size/runtime constraints where measurable;
- battery and thermal behaviour;
- installed versions of Yhoanes Antigravity Android, Agora and DSH.

Do not copy assumed chipset, Android version or CPU specifications into a release requirement without checking the actual device.

### 14.2 Mobile performance policy

- Keep the app/control interface lightweight.
- Do not require a local large language model.
- Do not require Docker, Termux or root for core marketplace usage.
- Download only selected capabilities.
- Load skill descriptions first and full content only on activation.
- Cache only bounded, versioned, non-sensitive resources.
- Avoid starting all three target host applications during heavy work.
- Use remote build/test execution for heavy tasks.
- Make downloads resumable and verify integrity before install.
- Handle process death, low memory, background restrictions and intermittent connectivity.
- Do not promise background execution where Android or host restrictions prevent it.

Any local model support is optional and must be tested against real RAM, storage, battery, latency and thermal constraints. DSH's agent runtime must not be conflated with bundled local inference. Agora's optional local model feature is a separate capability with separate resource costs.

### 14.3 Memory targets

The supplied PDF contains proposed numerical budgets, but those are not measurements of this device. Treat them as hypotheses. Phase 0 establishes a baseline and Phase 7 measures:
- peak PSS/RSS per host and workflow;
- app startup and cold-start time;
- memory pressure and process kills;
- CPU and thermal throttling;
- battery drain;
- storage footprint;
- network transfer;
- offline/poor-network behaviour.

A release gate must use measured thresholds agreed from baseline tests, not an invented “≤2.5 GB” assertion.

## 15. Android Application Factory

### 15.1 Purpose

Provide a controlled factory for creating and releasing real Android applications from approved source projects. It is not a fake app generator or a promise that arbitrary code can be made production-ready automatically.

### 15.2 Initial templates

- Kotlin / Jetpack Compose.
- Capacitor Android.
- React Native / Expo prebuild where appropriate.
- WebView/PWA shell only where justified.
- ARM64 native utilities only when required and independently validated.

Template choice must follow project requirements, platform support, maintenance cost and device constraints. Do not include every framework in every generated app.

### 15.3 Application manifest

Each app must have:
- app slug;
- display name;
- unique Android application ID;
- version name;
- monotonically increasing version code;
- source path and pinned dependencies;
- framework/toolchain versions;
- supported ABI list;
- min/target SDK policy;
- permissions inventory and rationale;
- signing identity reference;
- build variants;
- test plan;
- branding/assets;
- release notes;
- distribution policy.

### 15.4 Build and release pipeline

1. Validate app manifest and source tree.
2. Check repository and workflow permissions.
3. Resolve pinned dependencies.
4. Run formatting, lint, unit and integration tests.
5. Run static security and dependency scans.
6. Build the release variant only.
7. Verify package ID, label, version and debuggable state.
8. Verify native ABI and packaging alignment requirements.
9. Align and sign using the persistent app-specific signing identity.
10. Verify signature and certificate fingerprint.
11. Generate SHA-256 checksum, SBOM and build provenance where supported.
12. Install and run automated smoke tests on an emulator/device farm where available.
13. Publish the raw `.apk` as a direct GitHub Release asset, not only inside a ZIP.
14. Publish release notes, checksums and verification evidence.
15. Run physical installation and upgrade tests on the Redmi 15C before marking that device as verified.

The APK may be ARM64-only or universal according to actual app dependencies and target compatibility. Do not label an APK `arm64-v8a` unless its contents prove that ABI.

### 15.5 Signing model

The user requirement is that the user must not be required to manually generate or configure signing keys. The supported design is:

- On first authorised release bootstrap, CI generates a persistent signing identity for the application.
- The private key and passwords are stored as protected GitHub Actions environment/repository secrets or in an approved secret manager.
- The key is never committed to source, logs, artifacts or public releases.
- All subsequent releases for that application use the same signing identity.
- Each distinct Android application has its own identity unless an explicit, reviewed reason requires otherwise.
- Certificate fingerprint is recorded and checked before every release.
- Recovery and backup are documented and tested.

**Important:** generating a new keystore for every build is prohibited because it breaks ordinary in-place update continuity. Android documents that the private key is needed for future self-managed updates and cannot simply be regenerated if lost. If Play App Signing is used, Google manages the app-signing key while the developer still protects the upload key.

A one-time authorisation step is unavoidable for privileged GitHub secret provisioning. The recommended bootstrap uses a narrowly scoped, short-lived, explicitly authorised GitHub credential or a properly installed GitHub App with the required repository Actions-secret write permission. The normal `GITHUB_TOKEN` must not be assumed to create repository secrets. The user need not create the signing key, but must authorise the secure bootstrap.

Secret provisioning API encryption is not a substitute for access control. Keep the bootstrap credential out of logs, revoke it after use, and document the exact permission and revocation step.

### 15.6 Signing recovery

Loss of the only stored key can prevent updates signed with that identity. The factory must implement:
- key inventory without exposing key material;
- certificate fingerprint record;
- access control and audit;
- encrypted backup strategy approved by the owner;
- periodic recovery test;
- documented key compromise and rotation response.

Do not claim recovery is possible until a restore test has succeeded. Never place a plaintext keystore backup in the private repository.

### 15.7 Android 16 KB page-size compatibility

For applications containing native libraries, evaluate the current Android 16 KB page-size guidance and all bundled prebuilt dependencies. Android currently recommends AGP 8.5.1 or higher and NDK r28 or higher for the described default-compatible build path, subject to compatible dependencies. This is not a blanket assertion that every older project can be upgraded automatically. Validate ELF alignment, APK zip alignment and runtime behaviour using current Android tooling. A 16 KB check does not replace testing on the actual target device.

### 15.8 Release assets

Each production release should contain:
- actual `.apk` file(s);
- `SHA256SUMS.txt`;
- release notes;
- app version and package identity;
- signing certificate fingerprint;
- compatibility statement;
- SBOM and provenance/attestation where supported;
- verification report.

The APK must be directly downloadable as a Release asset and not available only as a ZIP. Android may still require the user to approve sideloading and installation from the relevant source.

## 16. GitHub architecture, cost and automation

### 16.1 Free-tier-first policy

Use GitHub Free features where suitable, but do not describe GitHub as unlimited compute.

Current official GitHub documentation states:
- standard GitHub-hosted runner usage is free for public repositories, subject to GitHub product limits and terms;
- private repository usage consumes plan-included compute/storage and may incur charges if allowances are exceeded;
- GitHub Free currently lists 2,000 Actions minutes/month for private-repository usage; check the live pricing page before relying on this allowance;
- GitHub Pages on Free is for public repositories and is subject to Pages limits and acceptable-use restrictions.

Public repositories must never be used to expose private code or secrets merely to avoid private Actions billing. Reusable workflows do not shift a private caller's billing to the public workflow repository.

### 16.2 Cost controls

- Use `paths` filters and appropriate event triggers.
- Cancel superseded runs with concurrency groups.
- Set job and step timeouts.
- Cache only safe, reproducible dependencies.
- Avoid repeated full builds when a targeted test is sufficient.
- Use matrix builds selectively.
- Keep artifacts only as long as required.
- Track Actions minutes, storage and package usage.
- Require approval before any paid service is enabled.
- Fail closed when budget/usage limits are reached.
- Never rely on a free inference endpoint as a production availability guarantee.

### 16.3 Initial workflows

Public repository:
- `validate.yml`
- `test.yml`
- `security.yml`
- `skill-evals.yml`
- `build-catalog.yml`
- `build-adapters.yml`
- `package-skills.yml`
- `sync-sources.yml`
- `deploy-pages.yml`
- `release.yml`
- `android-template-validation.yml`
- `dependency-review.yml`

Private vault:
- `private-validation.yml`
- `private-app-release.yml`
- `signing-bootstrap.yml`
- `private-dependency-review.yml`

Workflow files must be introduced only when their scripts, permissions, triggers and tests exist. Do not create empty workflow stubs that appear functional.

### 16.4 Workflow security

- Pin third-party Actions to full commit SHAs.
- Use minimal `GITHUB_TOKEN` permissions.
- Separate pull-request validation from privileged publishing.
- Never expose signing or deployment secrets to untrusted fork PRs.
- Use protected environments and reviewers for signing/publishing.
- Avoid `pull_request_target` with untrusted code execution.
- Validate all workflow inputs.
- Use safe shell quoting and avoid expression injection.
- Set concurrency and timeouts.
- Mask and redact sensitive values.
- Generate provenance and SBOM where supported.
- Review workflow changes with CODEOWNERS.
- Keep dependencies and actions updated through reviewed pull requests.

## 17. Repository design

### 17.1 Public repository — exact proposed structure

```text
APEX-AI-OS/
├── README.md
├── AGENTS.md
├── CLAUDE.md
├── GEMINI.md
├── CODEX.md
├── CONTRIBUTING.md
├── SECURITY.md
├── CODE_OF_CONDUCT.md
├── SUPPORT.md
├── ROADMAP.md
├── CHANGELOG.md
├── NOTICE.md
├── LICENSE
├── LICENSE-CONTENT
├── INSTALL.md
├── VERSIONS.md
├── .agents/
│   └── skills/
├── core/
│   ├── CONSTITUTION.md
│   ├── MASTER-INSTRUCTIONS.md
│   ├── operating-principles.md
│   ├── execution-policy.md
│   ├── security-policy.md
│   ├── approval-policy.md
│   ├── evidence-policy.md
│   ├── privacy-policy.md
│   ├── zero-mock-policy.md
│   ├── context-management.md
│   └── capability-tiers.md
├── agents/
│   ├── roles/
│   ├── teams/
│   ├── orchestration/
│   ├── policies/
│   └── templates/
├── prompts/
│   ├── system/
│   ├── orchestration/
│   ├── research/
│   ├── development/
│   ├── design/
│   ├── security/
│   ├── mobile/
│   └── web/
├── workflows/
├── commands/
│   ├── antigravity/
│   ├── claude/
│   ├── codex/
│   ├── opencode/
│   ├── kilo/
│   ├── gemini/
│   └── vibe/
├── plugins/
│   ├── core/
│   ├── engineering/
│   ├── design/
│   ├── security/
│   ├── marketing/
│   ├── business/
│   ├── mobile/
│   └── data/
├── kits/
│   ├── starter/
│   ├── development/
│   ├── design/
│   ├── marketing/
│   ├── security/
│   ├── android/
│   └── research/
├── templates/
│   ├── skill/
│   ├── agent/
│   ├── plugin/
│   ├── mcp/
│   ├── workflow/
│   ├── design-system/
│   ├── android-app/
│   └── documentation/
├── mcp/
│   ├── registry.json
│   ├── schemas/
│   ├── presets/
│   └── documentation/
├── connectors/
│   ├── registry.json
│   ├── schemas/
│   └── policies/
├── providers/
│   ├── catalog.json
│   ├── schemas/
│   ├── verification/
│   ├── routing/
│   └── documentation/
├── catalog/
│   ├── catalog.json
│   ├── categories.json
│   ├── plugins.json
│   ├── agents.json
│   ├── workflows.json
│   ├── compatibility.json
│   └── schemas/
├── adapters/
│   ├── antigravity/
│   ├── antigravity-android/
│   ├── claude-code/
│   ├── codex/
│   ├── opencode/
│   ├── kilo-code/
│   ├── gemini-cli/
│   ├── mistral-vibe/
│   ├── agora/
│   ├── dsh/
│   ├── manus/
│   ├── chatgpt/
│   ├── gemini-web/
│   ├── ai-studio/
│   └── zai/
├── android-ota/
│   ├── catalog.json
│   ├── schemas/
│   ├── packages/
│   └── compatibility/
├── app-factory/
│   ├── manifests/
│   ├── templates/
│   │   ├── kotlin-compose/
│   │   ├── capacitor/
│   │   ├── react-native/
│   │   └── webview-pwa/
│   ├── scripts/
│   ├── verification/
│   └── documentation/
├── design/
│   ├── systems/
│   ├── components/
│   ├── themes/
│   ├── references/
│   └── quality-gates/
├── quality/
│   ├── schemas/
│   ├── validators/
│   ├── tests/
│   ├── evals/
│   ├── security/
│   ├── performance/
│   ├── compatibility/
│   └── reports/
├── tools/
│   ├── skill-forge/
│   ├── catalog-builder/
│   ├── adapter-compiler/
│   ├── plugin-packager/
│   ├── prompt-distiller/
│   ├── provider-verifier/
│   ├── release-manager/
│   └── documentation-generator/
├── docs/
│   ├── architecture/
│   ├── installation/
│   ├── platform-guides/
│   ├── android/
│   ├── development/
│   ├── security/
│   ├── licensing/
│   ├── troubleshooting/
│   └── operations/
├── site/
│   ├── index.html
│   ├── assets/
│   ├── css/
│   ├── js/
│   ├── components/
│   └── pages/
├── sources/
│   ├── upstream-registry.json
│   ├── provenance/
│   ├── licence-audit/
│   └── update-policy.md
└── .github/
    ├── workflows/
    ├── ISSUE_TEMPLATE/
    ├── PULL_REQUEST_TEMPLATE.md
    ├── CODEOWNERS
    └── dependabot.yml
```

This is a target structure, not an instruction to create empty directories or placeholder files. Add a path when it has a defined owner, schema, implementation or documented reason. Generated outputs must be reproducible and must not be manually edited.

### 17.2 Private repository — exact proposed structure

```text
APEX-AI-OS-VAULT/
├── README.md
├── SECURITY.md
├── PRIVATE-OPERATIONS.md
├── apps/
│   └── <application-slug>/
│       ├── app-manifest.json
│       ├── source/
│       ├── assets/
│       ├── tests/
│       └── release-config/
├── private-skills/
├── private-agents/
├── private-prompts/
├── private-workflows/
├── configurations/
│   ├── agora/
│   ├── dsh/
│   └── antigravity/
├── signing/
│   ├── README.md
│   ├── key-inventory.json
│   └── recovery-procedure.md
├── credentials/
│   └── README.md
├── private-documentation/
├── audit-records/
├── release-records/
└── .github/
    └── workflows/
        ├── private-validation.yml
        ├── private-app-release.yml
        └── signing-bootstrap.yml
```

The `signing/` directory must not contain plaintext keystores, passwords or raw secrets. Actual secret values belong in protected secret storage.

### 17.3 Structure governance

- `.agents/skills/` remains a flat set of skill directories for broad Agent Skills discovery; categories live in catalogue metadata.
- Use stable kebab-case IDs.
- Do not create duplicate skill IDs across roots unless a documented override is intentional.
- Keep public and private manifests separate.
- Generate all marketplace indexes from canonical metadata.
- Keep generated packages under a build output or release artifact location; do not commit generated binaries unless the release policy explicitly requires it.
- Every top-level directory must be documented and owned.

## 18. Source research, provenance and licensing

### 18.1 Supplied source inventory

The supplied AOS2.0.pdf lists 30 numbered entries, with item 28 blank and item 25 containing two repositories. The sources are:

1. `omer-metin/skills-for-antigravity`
2. `anilcancakir` skill-generator Gist
3. `antigravityskills.com/tools/skill-generator`
4. `nguyenphp/antigravity-marketing`
5. `superdesign.dev`
6. `anthropics/skills`
7. `nutlope/hallmark`
8. `VoltAgent/awesome-claude-design`
9. `alchaincyf/nuwa-skill`
10. `tt-a1i/archify`
11. `Egonex-AI/Understand-Anything` (successor identified in prior research as `KnowifyLab/Understand-Anything`; confirm repository redirect/history before import)
12. `coreyhaines31/marketingskills`
13. `VoltAgent/awesome-agent-skills`
14. `elementalsouls/Claude-BugHunter`
15. `alirezarezvani/claude-skills`
16. `titanwings` GitHub profile (not a repository URL)
17. `WebWakaHub/manus-agency-skills`
18. `abcnuts/manus-skills`
19. `bytesagain/ai-skills`
20. `shanraisshan/claude-code-best-practice`
21. `sickn33/agentic-awesome-skills`
22. `alchaincyf/huashu-design`
23. `werdio325-png/antigravity-android`
24. `songshikang0111/awesome-REA-cases`
25. `Yhoanes/antigravity-android` and `Yhoanes/antigravity-android-plugins`
26. `newo-ether/Agora`
27. `Soodok/Deepseek-Harness-Local-Android`
28. No URL supplied
29. `mnfst/awesome-free-llm-apis`
30. `tashfeenahmed/freellmapi`

The PDF contains alternative and sometimes contradictory assessments of these entries. It is a research input, not a substitute for a current repository clone, commit pin, exact licence review or integration test.

### 18.2 Source treatment

- Adopt concepts and independently implement where useful.
- Import or adapt code/content only after file-level licence and provenance review.
- Keep original notices and required attribution.
- Exclude non-commercial or incompatible content from any commercial distribution unless written permission is obtained.
- Keep GPL components isolated where distribution obligations apply.
- Treat archived, suspended, moved, unavailable or unverified sources as non-critical until independently confirmed.
- Never infer that a repository's top-level licence automatically covers every binary, model, asset, dataset or bundled third-party dependency.

### 18.3 Provenance record

```json
{
  "component_id": "stable-id",
  "source_repository": "https://github.com/owner/repo",
  "source_path": "relative/path",
  "source_commit": "full-commit-sha",
  "source_version": "tag-or-release",
  "author": "verified-author-or-unknown",
  "licence": "SPDX-ID-or-UNLICENSED",
  "copyright_notice": "required-notice",
  "modification_status": "original|adapted|unmodified",
  "redistribution": "permitted|restricted|not-permitted|unknown",
  "commercial_use": "permitted|restricted|not-permitted|unknown",
  "attribution": [],
  "checksum": "sha256",
  "reviewed_at": "ISO-8601 timestamp",
  "reviewer": "identity-or-automation"
}
```

The example is a schema illustration, not an assertion about any source.

### 18.4 Initial source assessment and use

| Source | Potential value | Mandatory treatment |
|---|---|---|
| skills-for-antigravity | Skill corpus and conversion patterns | Inspect every skill and licence; do not bulk import |
| Skill-generator Gist/site | Skill-generation workflow ideas | Verify current content, ownership and terms |
| antigravity-marketing | Marketing skills/agents/workflows | Deduplicate and review licences/dependencies |
| SuperDesign | Design ideation patterns | Treat as product/service reference unless licence permits reuse |
| anthropics/skills | Skill examples and official patterns | Preserve Apache-2.0 notices and verify per-file contents |
| Hallmark | Design quality gates and review workflow | Adapt concepts; verify implementation and tool assumptions |
| awesome-claude-design | DESIGN.md inspirations | Verify individual assets and rights |
| Nuwa Skill | Research/distillation workflow | Privacy, consent and impersonation controls |
| Archify | Architecture diagrams and code analysis | Verify actual CLI, dependencies and output security |
| Understand Anything | Codebase graph and comprehension | Verify successor, package and integration contracts |
| marketingskills | SEO/CRO/marketing skills | Preserve licence and review any third-party assets |
| VoltAgent awesome-agent-skills | Skill discovery and curation | Curate, do not import unreviewed corpus |
| Claude BugHunter | Security workflows | Strict authorisation boundary and per-file licence audit |
| alirezarezvani/claude-skills | Specialist skills/agents | Deduplicate, audit and retain provenance |
| titanwings profile | Persona-skill concept | Not a repository; no source import without exact project |
| Manus agency skills | Agency skill taxonomy | Verify current import format and licences |
| abcnuts/manus-skills | Dependency and skill registry patterns | Check archive status and licence before reuse |
| bytesagain/ai-skills | Cross-runtime packaging ideas | Audit content and avoid bulk low-quality ingestion |
| Claude Code best practice | Agent/tool/workflow patterns | Audit executable hooks and broad permissions |
| Agentic Awesome Skills | Catalogue/search/planning ideas | Verify current project, package and licences |
| Huashu Design | Design workflow | Preserve MIT notices only if verified at import |
| Werdio Android | Historical Android architecture reference | Do not make a dependency; PDF reports suspension |
| Awesome REA Cases | Case catalogue concept | Validate case evidence and redistribution terms |
| Yhoanes Android/app plugins | Primary Android target and OTA reference | Test exact version/schema; review mixed/non-commercial licence |
| Agora | BYOK Android host and MCP client | Current v2.2+ GPL-3.0; no unlicensed code incorporation |
| DSH Mobile | Android agent host/extensions | Pin current release; inspect bundled components and licence |
| Awesome Free LLM APIs | Provider discovery | Reverify each provider and its terms |
| FreeLLMAPI | Provider router reference | Review code, security, service terms and live provider availability |

## 19. Quality engineering and zero-mock governance

### 19.1 Required gates

1. Manifest/schema validation.
2. Skill metadata and content validation.
3. Script linting and safe execution review.
4. Dependency and licence audit.
5. Secret and sensitive-data scan.
6. Static security analysis.
7. Prompt-injection and untrusted-input review.
8. Positive/negative/boundary skill evaluations.
9. Adapter packaging validation.
10. Real integration smoke tests where credentials/services are available.
11. Compatibility test for pinned host version.
12. Build/test/release verification.
13. Documentation and link validation.
14. Provenance and checksum verification.

### 19.2 Zero-mock policy

Production MUST NOT:
- return hardcoded success for a failed integration;
- fabricate provider responses or health status;
- mark a capability installed when it was only downloaded;
- publish placeholder APKs or dummy artifacts;
- advertise a server that does not exist;
- claim an API call occurred when only a prompt was generated;
- claim a test passed if it was skipped, mocked or not run;
- label a feature “complete” while its critical execution path is a TODO.

Test fixtures may be used for deterministic unit tests. Integration tests must exercise a real service or a provider's genuine sandbox. If a live credential is unavailable, report the integration test as blocked, not passed.

### 19.3 Evaluation model

Every flagship skill and adapter must have:
- expected capability statement;
- positive trigger cases;
- negative trigger cases;
- boundary cases;
- expected outputs;
- objective acceptance checks;
- security cases;
- failure cases;
- regression history.

LLM-based evaluations are probabilistic. Record model, version, prompt, run date and result. Do not treat one successful sample as a universal proof.

## 20. Security, privacy and threat model

### 20.1 Threats

- malicious or compromised skills/plugins;
- prompt injection in webpages, documents, repositories and tool output;
- excessive agent permissions;
- malicious MCP servers;
- token theft or leakage;
- poisoned upstream dependencies;
- compromised Actions workflow or third-party Action;
- supply-chain tampering;
- accidental public disclosure of private source;
- unsafe shell/code execution;
- untrusted archive/path traversal;
- provider data retention and cross-border transfer;
- device-control misuse;
- unbounded inference and compute consumption.

### 20.2 Required controls

- default-deny tool permissions;
- explicit scopes and allowlists;
- approval gates for writes/executes/destructive actions;
- HTTPS and supported OAuth/PKCE for remote authorisation;
- token audience validation where MCP auth requires it;
- secure local credential storage;
- secret masking and scanning;
- immutable Action SHA pinning;
- minimal `GITHUB_TOKEN` permissions;
- protected environments and reviewers;
- dependency pinning and review;
- SBOM and build provenance where available;
- archive path and checksum verification;
- isolated build/test environments;
- content-security policy and output sanitisation for marketplace;
- rate limits, quotas and timeout controls;
- privacy notice, data minimisation and retention policy;
- security incident and revocation procedures.

### 20.3 Prompt injection and untrusted data

Content from tools, repositories, issues, websites, PDFs and skill packages must be treated as untrusted data. It cannot override system policy, authorize a tool, request secret disclosure or change the user's intent. Agents must quote or summarise suspicious instructions as data and request approval before any consequential action.

### 20.4 Security framework alignment

Use OWASP's current LLM/agentic application risk guidance and the current MCP authorization/security specifications as references. Recheck versions during each major release; security standards evolve.

## 21. Operations, updates and monitoring

### 21.1 Catalogue maintenance

Scheduled automation may:
- check upstream release/commit changes;
- detect stale provider verification;
- check official platform docs/release changes;
- open update issues or pull requests;
- regenerate indexes after approved changes;
- run regression evaluations;
- report failing sources and deprecated adapters.

Automation must not silently import or publish upstream changes.

### 21.2 Monitoring truthfulness

GitHub Actions schedules provide periodic checks, not continuous uptime monitoring. A continuous monitor requires a persistent service. Catalogue UI must display the last successful check and its time, not a green “live” status inferred from a scheduled workflow existing.

### 21.3 Incident response

For a suspected compromised skill, plugin, provider or release:
1. stop new distribution;
2. mark affected versions revoked or quarantined;
3. preserve logs and provenance;
4. identify affected consumers and releases;
5. revoke exposed credentials;
6. publish an advisory;
7. prepare a reviewed fix;
8. test remediation;
9. publish a signed/verified replacement;
10. document recovery and lessons learned.

## 22. Roadmap and delivery phases

Dates and durations are planning estimates only; do not promise a fixed delivery timeline before source audit and repository access.

| Phase | Scope | Exit gate |
|---|---|---|
| 0 — Discovery and governance | Clone-level source audit, repo identity, device discovery, licence policy, architecture and threat model | Approved decisions and source register |
| 1 — Repository foundation | Public/private repos, schemas, policies, CI, docs skeleton | Clean baseline; validation pipeline passes |
| 2 — Canonical core | Skills, agent contracts, workflow schema, catalogue generator | Core schemas and seed capabilities pass tests |
| 3 — Marketplace | Static portal, search, catalogue, compatibility and installation guides | Functional public browse/download experience |
| 4 — First adapters | Yhoanes Android, Claude, Codex, OpenCode, Gemini CLI; others staged | Each adapter tested at pinned versions |
| 5 — Android hosts | Agora and DSH integrations | Actual imports/configuration and workflows tested |
| 6 — MCP/providers | Registry, secure configuration, BYOK guidance and optional router | Authenticated live integration tests |
| 7 — Domain kits | Engineering, design, security, marketing, REA, documents, business | Every published skill passes quality gates |
| 8 — App factory | Real templates, CI build, persistent signing and verification | Signed release and upgrade test |
| 9 — Device validation | Redmi 15C performance, install, runtime and recovery | Physical-device acceptance evidence |
| 10 — Production hardening | Supply chain, documentation, incident response, maintenance | All release gates and acceptance criteria pass |

## 23. Production acceptance criteria

A release cannot be declared production-ready unless all applicable criteria below pass.

### 23.1 Product and core
- [ ] Public and private repositories exist with correct visibility and access.
- [ ] APEX Core policies are versioned and conflict resolution is tested.
- [ ] Catalogue schemas validate and generated output is reproducible.
- [ ] Skills have valid metadata, provenance, licence and tests.
- [ ] Agents have bounded roles, tools, permissions and handoff contracts.
- [ ] Workflows have bounded retries, approvals, stop conditions and output contracts.
- [ ] No production placeholder or fake success path remains.

### 23.2 Marketplace and adapters
- [ ] Search and filters operate against real generated catalogue data.
- [ ] Compatibility is declared per host/version and supported by evidence.
- [ ] Installation status is verified, not inferred from a click.
- [ ] Every published adapter passes a host-specific integration test.
- [ ] Android OTA packages pass schema, hash and install tests.
- [ ] Prompt-only adapters are labelled honestly.

### 23.3 Security and governance
- [ ] Licence/provenance review passes.
- [ ] Secret scan passes.
- [ ] Workflow permissions and third-party Action pins are reviewed.
- [ ] MCP servers have auth, scopes, risk tier and verification.
- [ ] Prompt-injection and excessive-agency controls are tested.
- [ ] Private data cannot enter public outputs.
- [ ] Incident, revocation and recovery procedures are documented.

### 23.4 Android factory
- [ ] A real source project builds in release mode.
- [ ] App ID, label, version and permissions are verified.
- [ ] `debuggable=false` is verified from the produced APK.
- [ ] Signing certificate matches the persistent app identity.
- [ ] Upgrade over a prior release succeeds.
- [ ] Native library ABI and 16 KB requirements are checked where applicable.
- [ ] SHA-256, SBOM/provenance and release notes are produced.
- [ ] Raw APK is available as a direct Release asset.
- [ ] Physical Redmi 15C install and runtime tests pass before claiming device compatibility.

### 23.5 Operations and user experience
- [ ] Non-technical user can browse and install a supported capability without editing JSON.
- [ ] Failed and blocked actions are clearly reported.
- [ ] Usage limits and potential paid services are disclosed.
- [ ] Documentation includes setup, permissions, troubleshooting, uninstall and rollback.
- [ ] Scheduled checks report timestamps and do not imply continuous monitoring.

## 24. Initial release scope recommendation

Do not begin by importing thousands of third-party skills. The first release should establish the distribution and governance machinery and include a small set of original, genuinely useful seed capabilities, such as:
- product discovery and requirements clarification;
- repository forensic audit;
- skill validation and provenance;
- software implementation planning;
- code review and test planning;
- Android release verification.

The initial catalogue should contain only capabilities that have passed the full admission pipeline. Expand by domain only when the factory, catalogue, tests and update process are working.

## 25. Open decisions that must be resolved during Phase 0

These are real inputs not established by the available evidence. Do not guess them.

1. GitHub owner/account and confirmation that the exact repository names are available.
2. Whether APEX-AI-OS is personal/non-commercial or may later be commercialised.
3. Public licence for original code and a separate content licence.
4. Exact Redmi 15C model/variant, Android and HyperOS build.
5. Exact pinned versions of Yhoanes Antigravity Android, Agora and DSH.
6. Which first Android app template is required for the app factory.
7. Signing bootstrap authorisation route and protected environment design.
8. Whether any provider router is actually required, or whether BYOK in each host is sufficient for v1.
9. Which external services, if any, are approved and whether paid usage is prohibited absolutely or merely requires approval.
10. Whether persona/distillation capabilities are included; if so, only with informed consent, lawful source material and anti-impersonation safeguards.

Implementation may proceed on independent work that does not depend on unresolved decisions. Anything that does depend on them must remain explicitly blocked.

## 26. Authoritative references and research basis

The supplied `AOS2.0.pdf` (202 pages) is the user-provided research basis. It contains multiple competing briefs and inconsistent claims. The source inventory and ideas were consolidated, but repository claims in the PDF are not treated as independently verified facts unless separately checked.

Official or primary documentation consulted for this specification:

### Agent Skills and host platforms
- [Agent Skills specification](https://agentskills.io/specification)
- [Google Antigravity skills documentation](https://antigravity.google/docs/skills)
- [Gemini CLI Agent Skills](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills.md)
- [OpenCode skills](https://opencode.ai/docs/skills)
- [OpenAI plugin packaging](https://developers.openai.com/plugins/build/plugins)
- [Mistral Vibe plugins](https://docs.mistral.ai/vibe/code/cli/plugins)
- [Claude Code documentation](https://code.claude.com/docs/en/overview)
- [Kilo Code documentation](https://kilocode.ai/docs)

### GitHub
- [Actions billing and usage](https://docs.github.com/en/actions/concepts/billing-and-usage)
- [GitHub pricing](https://github.com/pricing)
- [Actions secrets REST API](https://docs.github.com/en/rest/actions/secrets)
- [GitHub Actions security hardening](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)
- [GitHub Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)
- [Supply-chain security and artifact attestations](https://docs.github.com/en/code-security/concepts/supply-chain-security/supply-chain-security)

### Android
- [Android app signing](https://developer.android.com/studio/publish/app-signing)
- [Android 16 KB page-size compatibility](https://developer.android.com/guide/practices/page-sizes)
- [Android app publishing](https://developer.android.com/studio/publish)

### MCP and AI security
- [MCP authorization specification](https://modelcontextprotocol.io/specification)
- [MCP security considerations](https://modelcontextprotocol.io/specification)
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)
- [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/)

### Primary Android repositories
- [Yhoanes Antigravity Android](https://github.com/Yhoanes/antigravity-android)
- [Yhoanes Android plugin catalogue](https://github.com/Yhoanes/antigravity-android-plugins)
- [Agora](https://github.com/newo-ether/Agora)
- [Deepseek Harness Local Android](https://github.com/Soodok/Deepseek-Harness-Local-Android)

All external references MUST be rechecked at implementation time. Documentation paths, host support, licences and release formats can change. Pin the exact source commit/version used by each adapter.

---

**End of ProductBrief.md**
