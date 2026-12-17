#!/usr/bin/env python3
"""APEX Skill Forge — scaffold generator.

Creates a new canonical skill skeleton under .agents/skills/<id>/ from
templates/skill/SKILL.template.md, enforcing Agent Skills naming rules and
refusing to overwrite. The generated skeleton is intentionally incomplete:
the forge prints the remaining contract sections the author must fill before
validation can pass.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
DESCRIPTION_MAX = 1024


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Scaffold a new APEX skill")
    ap.add_argument("skill_id", help="kebab-case skill identifier (must match dir name)")
    ap.add_argument("--description", required=True,
                    help=f"activation description (max {DESCRIPTION_MAX} chars)")
    ap.add_argument("--category", default="software-engineering-and-architecture")
    ap.add_argument("--risk-tier", default="T0", choices=["T0", "T1", "T2", "T3", "T4"])
    ap.add_argument("--repo-root", default=".")
    args = ap.parse_args(argv)

    repo = Path(args.repo_root).resolve()
    sid = args.skill_id
    if not NAME_RE.match(sid):
        print(f"error: skill id {sid!r} must be lowercase alphanumerics and single hyphens", file=sys.stderr)
        return 2
    if len(sid) > 64:
        print("error: skill id exceeds 64 characters", file=sys.stderr)
        return 2
    if len(args.description) > DESCRIPTION_MAX or not args.description.strip():
        print(f"error: description must be 1..{DESCRIPTION_MAX} chars", file=sys.stderr)
        return 2

    target = repo / ".agents" / "skills" / sid
    if target.exists():
        print(f"error: {target} already exists; refusing to overwrite", file=sys.stderr)
        return 2

    template = repo / "templates" / "skill" / "SKILL.template.md"
    if not template.is_file():
        print(f"error: template missing: {template}", file=sys.stderr)
        return 2

    body = template.read_text(encoding="utf-8")
    body = body.replace("{{SKILL_ID}}", sid)
    body = body.replace("{{DESCRIPTION}}", args.description.replace("\n", " "))
    body = body.replace("{{CATEGORY}}", args.category)
    body = body.replace("{{RISK_TIER}}", args.risk_tier)

    (target / "references").mkdir(parents=True)
    (target / "SKILL.md").write_text(body, encoding="utf-8")
    (target / "references" / "notes.md").write_text(
        "# Reference notes\n\nMove detailed material here; keep SKILL.md body within the\n"
        "progressive-disclosure budget (<=500 lines, ~5000 tokens).\n",
        encoding="utf-8")

    print(f"scaffolded {target.relative_to(repo)}")
    print("next steps:")
    print("  1. fill every contract section (validator lists missing ones)")
    print("  2. add eval cases to quality/evals/")
    print(f"  3. run: python3 quality/validators/apex_validate.py --skills")
    return 0


if __name__ == "__main__":
    sys.exit(main())
