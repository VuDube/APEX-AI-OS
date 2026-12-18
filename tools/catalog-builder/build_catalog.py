#!/usr/bin/env python3
"""APEX catalogue builder.

Generates catalog/*.json from canonical sources with byte-level determinism:
same repository tree -> identical output bytes. No wall-clock timestamps are
written unless APEX_BUILD_TIMESTAMP is explicitly set (used for release builds
only; CI reproducibility runs omit it).

Inputs
  .agents/skills/*/SKILL.md      (frontmatter: name, description, metadata.x-apex-*)
  agents/roles/*.md              (contract frontmatter)
  workflows/*.md                 (contract frontmatter)
  adapters/*/adapter.json        (host tiers/statuses)
  providers/catalog.json         (count only — entries are BYOK records)
  mcp/registry.json              (count only)
  connectors/registry.json       (count only)

Outputs (written only if changed; prints a summary)
  catalog/skills.json
  catalog/agents.json
  catalog/workflows.json
  catalog/catalog.json           (combined index)
  catalog/categories.json        (derived category list with counts)
  catalog/compatibility.json     (per-capability per-host status)
  catalog/build-manifest.json    (inputs + sha256 + generator + commit)

Generated files are committed, but never hand-edited; build-catalog.yml fails
the build if a fresh regeneration differs from what is committed.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "quality" / "validators"))
from apex_validate import AFSParser, split_frontmatter  # noqa: E402

GENERATOR_VERSION = "1.0.0"

HOST_ORDER = [
    "antigravity-android", "agora", "dsh", "antigravity", "claude-code", "codex",
    "opencode", "kilo-code", "gemini-cli", "mistral-vibe", "manus", "chatgpt",
    "gemini-web", "ai-studio", "zai",
]


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_frontmatter(path: Path) -> dict[str, Any] | None:
    try:
        fm, _ = split_frontmatter(path.read_text(encoding="utf-8"), path)
        return fm
    except Exception:
        return None


DEFAULT_TIER = "D_reference_only"
DEFAULT_STATUS = "not_assessed"


def compatibility_matrix(adapters: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    """One entry per host (not per capability): the host-level compatibility
    matrix. Per-capability per-host overrides would explode the catalogue
    with hundreds of repeated `not_assessed` rows at foundation; capabilities
    inherit this matrix until an adapter records a tested override."""
    out = []
    for host in HOST_ORDER:
        a = adapters.get(host) or {}
        out.append({
            "host": host,
            "tier": a.get("tier", DEFAULT_TIER),
            "status": a.get("status", DEFAULT_STATUS),
        })
    return out


def build(repo: Path) -> dict[str, Any]:
    adapters: dict[str, dict[str, Any]] = {}
    adapters_dir = repo / "adapters"
    if adapters_dir.is_dir():
        for aj in sorted(adapters_dir.glob("*/adapter.json")):
            try:
                adapters[aj.parent.name] = json.loads(aj.read_text(encoding="utf-8"))
            except json.JSONDecodeError:
                continue

    compat_matrix = compatibility_matrix(adapters)

    skills: list[dict[str, Any]] = []
    skills_dir = repo / ".agents" / "skills"
    for skill_dir in sorted(p for p in skills_dir.iterdir() if p.is_dir()):
        smd = skill_dir / "SKILL.md"
        if not smd.is_file():
            continue
        fm = load_frontmatter(smd) or {}
        meta = fm.get("metadata") or {}
        rel = smd.relative_to(repo).as_posix()
        content = smd.read_bytes()
        skills.append({
            "id": skill_dir.name,
            "kind": "skill",
            "title": skill_dir.name.replace("-", " ").title(),
            "description": fm.get("description", ""),
            "version": meta.get("x-apex-version", "0.0.0"),
            "category": meta.get("x-apex-category", "uncategorised"),
            "license": fm.get("license", "MIT"),
            "provenance": meta.get("x-apex-provenance", "original"),
            "risk_tier": meta.get("x-apex-risk-tier", "T0"),
            "status": "schema_validated",
            "path": rel,
            "content_sha256": sha256_bytes(content),
        })

    agents: list[dict[str, Any]] = []
    for md in sorted((repo / "agents" / "roles").glob("*.md")):
        if md.name == "README.md":
            continue
        fm = load_frontmatter(md)
        if not fm:
            continue
        rel = md.relative_to(repo).as_posix()
        agents.append({
            "id": fm.get("agent_id", md.stem),
            "kind": "agent",
            "title": fm.get("role", md.stem),
            "description": fm.get("mission", ""),
            "version": fm.get("version", "0.0.0"),
            "category": "core-intelligence-and-orchestration",
            "license": "CC-BY-4.0",
            "provenance": "original",
            "risk_tier": "T0",
            "status": "schema_validated",
            "path": rel,
            "content_sha256": sha256_bytes(md.read_bytes()),
        })

    workflows: list[dict[str, Any]] = []
    for md in sorted((repo / "workflows").glob("*.md")):
        if md.name in ("README.md",):
            continue
        fm = load_frontmatter(md)
        if not fm:
            continue
        rel = md.relative_to(repo).as_posix()
        workflows.append({
            "id": fm.get("workflow_id", md.stem),
            "kind": "workflow",
            "title": md.stem.replace("-", " ").title(),
            "description": fm.get("trigger", ""),
            "version": fm.get("version", "0.0.0"),
            "category": "bounded-procedures",
            "license": "CC-BY-4.0",
            "provenance": "original",
            "risk_tier": "T0",
            "status": "schema_validated",
            "path": rel,
            "content_sha256": sha256_bytes(md.read_bytes()),
        })

    providers = json.loads((repo / "providers" / "catalog.json").read_text(encoding="utf-8")) \
        if (repo / "providers" / "catalog.json").is_file() else {}
    mcp = json.loads((repo / "mcp" / "registry.json").read_text(encoding="utf-8")) \
        if (repo / "mcp" / "registry.json").is_file() else {}
    connectors = json.loads((repo / "connectors" / "registry.json").read_text(encoding="utf-8")) \
        if (repo / "connectors" / "registry.json").is_file() else {}

    commit = os.environ.get("GITHUB_SHA", "uncommitted")
    timestamp = os.environ.get("APEX_BUILD_TIMESTAMP")  # optional, release builds only

    def doc(name: str, items: list[dict[str, Any]]) -> dict[str, Any]:
        d: dict[str, Any] = {
            "schema": f"catalog/{name.replace('.json', '')}.schema.json#v1",
            "generator_version": GENERATOR_VERSION,
            "repo_commit": commit,
        }
        if timestamp:
            d["generated_at"] = timestamp
        d["counts"] = {"items": len(items)}
        d["items"] = items
        return d

    combined_items = skills + agents + workflows
    categories: dict[str, int] = {}
    for item in combined_items:
        categories[item["category"]] = categories.get(item["category"], 0) + 1
    categories_doc = {
        "schema": "catalog/categories.schema.json#v1",
        "generator_version": GENERATOR_VERSION,
        "repo_commit": commit,
        "counts": {"categories": len(categories)},
        "items": [
            {"category": k, "capability_count": v}
            for k, v in sorted(categories.items())
        ],
    }

    compatibility_doc = {
        "schema": "catalog/compatibility.schema.json#v1",
        "generator_version": GENERATOR_VERSION,
        "repo_commit": commit,
        "note": "Host-level matrix. Every capability inherits these tier/status values until an adapter records a tested per-capability override.",
        "counts": {"hosts": len(compat_matrix)},
        "items": compat_matrix,
    }

    catalog_doc = {
        "schema": "catalog/catalog.schema.json#v1",
        "generator_version": GENERATOR_VERSION,
        "repo_commit": commit,
        "compatibility_ref": "compatibility.json",
        "hosts_order": HOST_ORDER,
        "counts": {
            "skills": len(skills),
            "agents": len(agents),
            "workflows": len(workflows),
            "provider_records": len((providers or {}).get("providers", [])),
            "mcp_entries": len((mcp or {}).get("entries", [])),
            "connector_entries": len((connectors or {}).get("entries", [])),
        },
        "items": combined_items,
    }

    input_files = sorted(
        p for p in repo.rglob("*")
        if p.is_file()
        and not any(part in {".git", ".github", "build", "__pycache__", "node_modules"} for part in p.parts)
        and not ("catalog" in p.parts and p.suffix == ".json")
        and (".agents" in p.parts or "agents" in p.parts and "roles" in p.parts
             or "workflows" in p.parts or "adapters" in p.parts
             or p.name in {"catalog.json", "registry.json"})
    )
    manifest = {
        "schema": "catalog/build-manifest.schema.json#v1",
        "generator_version": GENERATOR_VERSION,
        "repo_commit": commit,
        "inputs": [
            {"path": p.relative_to(repo).as_posix(), "sha256": sha256_bytes(p.read_bytes())}
            for p in input_files
        ],
        "outputs": ["catalog/skills.json", "catalog/agents.json", "catalog/workflows.json",
                    "catalog/catalog.json", "catalog/categories.json",
                    "catalog/compatibility.json", "catalog/build-manifest.json"],
    }
    if timestamp:
        manifest["generated_at"] = timestamp

    return {
        "catalog/skills.json": doc("skills", skills),
        "catalog/agents.json": doc("agents", agents),
        "catalog/workflows.json": doc("workflows", workflows),
        "catalog/catalog.json": catalog_doc,
        "catalog/categories.json": categories_doc,
        "catalog/compatibility.json": compatibility_doc,
        "catalog/build-manifest.json": manifest,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="APEX catalogue builder")
    ap.add_argument("--repo-root", default=".")
    ap.add_argument("--check", action="store_true",
                    help="fail (exit 1) if regeneration would change committed files")
    ap.add_argument("--out", help="write to an alternate directory (build artifacts)")
    args = ap.parse_args(argv)

    repo = Path(args.repo_root).resolve()
    out_dir = Path(args.out).resolve() if args.out else repo
    result = build(repo)

    # repo_commit (and the release-only generated_at) are environment-volatile:
    # a committed manifest built locally says "uncommitted" while CI regenerates
    # with the push SHA. The reproducibility gate therefore compares documents
    # with those volatile fields normalised away; every content field (items,
    # counts, hashes, inputs) must still match byte-for-byte after canonical
    # serialisation.
    def canonical(doc: dict) -> str:
        d = json.loads(json.dumps(doc))  # deep copy
        d.pop("repo_commit", None)
        d.pop("generated_at", None)
        return json.dumps(d, indent=2, ensure_ascii=False, sort_keys=False) + "\n"

    changed: list[str] = []
    for rel, docdata in result.items():
        target = out_dir / rel
        payload = json.dumps(docdata, indent=2, ensure_ascii=False, sort_keys=False) + "\n"
        new_bytes = payload.encode("utf-8")
        if target.is_file():
            if target.read_bytes() == new_bytes:
                continue
            try:
                existing = json.loads(target.read_text(encoding="utf-8"))
            except (json.JSONDecodeError, UnicodeDecodeError):
                existing = None
            if existing is not None and canonical(existing) == canonical(docdata):
                continue  # differs only by volatile repo_commit/generated_at
        changed.append(rel)
        if not args.check:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(new_bytes)

    mode = "CHECK" if args.check else "WRITE"
    print(f"{mode}: {len(result)} catalogue documents; changed: "
          f"{', '.join(changed) if changed else 'none (byte-identical)'}")
    return 1 if args.check and changed else 0


if __name__ == "__main__":
    sys.exit(main())
