#!/usr/bin/env python3
"""APEX adapter compiler.

Consumes canonical skills (.agents/skills/*) and adapter declarations
(adapters/<host>/adapter.json) and emits per-host bundles under a BUILD
OUTPUT directory (default build/adapters, never committed):

  build/adapters/<host>/skills/<skill-id>/...   full skill directory copies
  build/adapters/<host>/INSTALL.md              host-specific install guidance
  build/adapters/<host>/bundle-manifest.json    file list + SHA-256 per file

Honesty rules enforced here:
  - If adapter.json has no confirmed skill_discovery_paths, every bundle is
    flagged install_path_unconfirmed=true and INSTALL.md says exactly that.
  - Bundles never alter skill content; hashes recorded match the canonical
    SKILL.md bytes.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
from pathlib import Path

AGENT_SKILLS_HOSTS = {
    "antigravity", "claude-code", "codex", "opencode", "kilo-code",
    "gemini-cli", "mistral-vibe",
}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def compile_host(repo: Path, host: str, adapter: dict, skills_root: Path,
                 out_root: Path) -> Path:
    host_dir = out_root / host
    if host_dir.exists():
        shutil.rmtree(host_dir)
    skills_out = host_dir / "skills"
    skills_out.mkdir(parents=True)

    copied: list[dict[str, str]] = []
    for skill_dir in sorted(p for p in skills_root.iterdir() if p.is_dir()):
        target = skills_out / skill_dir.name
        shutil.copytree(skill_dir, target)
        for f in sorted(target.rglob("*")):
            if f.is_file():
                copied.append({
                    "path": f.relative_to(host_dir).as_posix(),
                    "sha256": sha256_file(f),
                })

    paths = adapter.get("skill_discovery_paths", [])
    unconfirmed = not paths
    manifest = {
        "host": host,
        "adapter_version": adapter.get("adapter_version", "0.0.0"),
        "status": adapter.get("status", "not_assessed"),
        "install_path_unconfirmed": unconfirmed,
        "skills": [p.name for p in sorted(skills_root.iterdir()) if p.is_dir()],
        "files": copied,
    }
    (host_dir / "bundle-manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    lines = [
        f"# Install guide — {adapter.get('display_name', host)}",
        "",
        f"Adapter status: **{adapter.get('status', 'not_assessed')}** "
        f"(tier {adapter.get('tier', 'D_reference_only')}). "
        "These bundles are generated, not host-tested. Installation is confirmed "
        "only when the host itself lists the skill after you copy it.",
        "",
    ]
    if unconfirmed:
        lines += [
            "## Install location — UNCONFIRMED",
            "",
            "This adapter does not yet have a host-verified skill discovery path.",
            f"Consult the host's current official documentation before copying:",
            "",
        ]
        for ref in adapter.get("pinned_upstream_refs", []):
            lines.append(f"- {ref.get('kind')}: {ref.get('url')}")
        lines += [
            "",
            "After locating the correct directory in the host, copy each folder in",
            "`skills/` there, then confirm the host lists the skill. Record the path",
            "in `adapters/" + host + "/adapter.json` (skill_discovery_paths) and the",
            "test evidence before claiming integration.",
        ]
    else:
        lines += ["## Install locations (from adapter declaration)", ""]
        for p in paths:
            lines.append(f"- `{p}`")
        lines += [
            "",
            "Copy each folder under `skills/` into the appropriate location, then",
            "confirm the host lists and can activate the skill.",
        ]
    (host_dir / "INSTALL.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return host_dir


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="APEX adapter compiler")
    ap.add_argument("--repo-root", default=".")
    ap.add_argument("--out", default="build/adapters")
    ap.add_argument("--host", action="append", help="restrict to specific host(s)")
    args = ap.parse_args(argv)

    repo = Path(args.repo_root).resolve()
    adapters_dir = repo / "adapters"
    skills_root = repo / ".agents" / "skills"
    out_root = repo / args.out
    if not adapters_dir.is_dir() or not skills_root.is_dir():
        print("error: adapters/ or .agents/skills/ missing", file=sys.stderr)
        return 2

    hosts = args.host or [d.name for d in sorted(adapters_dir.iterdir()) if (d / "adapter.json").is_file()]
    compiled = []
    for host in hosts:
        aj = adapters_dir / host / "adapter.json"
        if not aj.is_file():
            continue
        adapter = json.loads(aj.read_text(encoding="utf-8"))
        d = compile_host(repo, host, adapter, skills_root, out_root)
        compiled.append(str(d.relative_to(repo)))
    print(f"compiled {len(compiled)} adapter bundle set(s) under {args.out}:")
    for c in compiled:
        print(f"  {c}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
