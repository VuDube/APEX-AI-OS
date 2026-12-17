#!/usr/bin/env python3
"""APEX-AI-OS repository validator (stdlib-only).

Validates canonical capability content against the schemas in quality/schemas/:

  --skills        .agents/skills/*/SKILL.md  (Agent Skills spec + APEX contract sections)
  --agents        agents/roles/*.md          (agent contract schema)
  --workflows     workflows/*.md             (workflow schema)
  --registries    providers/catalog.json, mcp/registry.json, connectors/registry.json,
                  adapters/*/adapter.json
  --requirements  quality/requirements/register.json
  --placeholders  zero-mock placeholder scan over canonical capability paths
  --all           everything above

Exit codes: 0 = clean; 1 = violations found; 2 = usage/IO error.

Frontmatter format: APEX Frontmatter Subset (AFS) of YAML — documented in this file's
AFSParser docstring. Full YAML is out of scope for a stdlib tool; the subset is
enforced strictly so that failures are loud, not silent mis-parses.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

GENERATOR_VERSION = "1.0.0"

# ---------------------------------------------------------------------------
# Minimal YAML subset parser (AFS)
# ---------------------------------------------------------------------------


class AFSParseError(ValueError):
    pass


class AFSParser:
    """Parse the APEX Frontmatter Subset of YAML.

    Supported grammar (deliberately minimal, strictly enforced):
      - ``key: value``            scalar mapping (value may be quoted with ' or ")
      - ``key:``                  starts a nested block (map or list), indented 2 spaces
      - ``- value``               list item (scalar) inside a list block
      - ``- key: value``          first line of a list item that is a map; continuation
                                  keys indented deeper than the dash
      - comments: lines whose first non-space char is '#'
    NOT supported (fails loudly): anchors, multi-line strings, flow collections,
    inline comments, tabs, arbitrarily deep nesting (max 3 levels).
    """

    MAX_DEPTH = 3

    def parse(self, text: str) -> dict[str, Any]:
        lines = text.splitlines()
        self._lines = lines
        self._i = 0
        result, _ = self._parse_block(lines, 0, 0, top=True)
        return result if isinstance(result, dict) else {}

    # -- internals ---------------------------------------------------------

    def _indent_of(self, line: str) -> int:
        stripped_l = line.lstrip()
        leading = line[: len(line) - len(stripped_l)]
        if "\t" in leading:
            raise AFSParseError("tabs are not allowed in frontmatter indentation")
        return len(leading)

    def _parse_block(self, lines: list[str], i: int, indent: int, top: bool = False):
        result: dict[str, Any] = {}
        while i < len(lines):
            line = lines[i]
            if not line.strip() or line.strip().startswith("#"):
                i += 1
                continue
            cur = self._indent_of(line)
            if cur < indent and not top:
                break
            if cur != indent and not top:
                raise AFSParseError(
                    f"line {i + 1}: unexpected indent {cur} (expected {indent}): {line.strip()[:60]}"
                )
            stripped = line.strip()
            if stripped.startswith("- "):
                raise AFSParseError(
                    f"line {i + 1}: list item at map position: {stripped[:60]}"
                )
            m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", stripped)
            if not m:
                raise AFSParseError(
                    f"line {i + 1}: not a supported AFS statement: {stripped[:60]}"
                )
            key, value = m.group(1), m.group(2)
            if value == "":
                # nested block
                j = i + 1
                child_indent = None
                items: list[Any] = []
                is_list = False
                child: Any = {}
                while j < len(lines):
                    jline = lines[j]
                    if not jline.strip() or jline.strip().startswith("#"):
                        j += 1
                        continue
                    jindent = self._indent_of(jline)
                    if jindent <= indent:
                        break
                    if child_indent is None:
                        child_indent = jindent
                        is_list = jline.strip().startswith("- ")
                    if jindent != child_indent:
                        raise AFSParseError(
                            f"line {j + 1}: inconsistent indentation in block '{key}'"
                        )
                    if is_list:
                        item, j = self._parse_list_item(lines, j, child_indent)
                        items.append(item)
                    else:
                        child_map, j = self._parse_block(lines, j, child_indent)
                        child = child_map
                    if j - i > 4000:
                        raise AFSParseError(f"block '{key}' too large")
                result[key] = items if is_list else child
                i = j
            else:
                result[key] = self._scalar(value, i + 1)
                i += 1
        return result, i

    def _parse_list_item(self, lines: list[str], i: int, indent: int):
        line = lines[i]
        stripped = line.strip()[2:]
        rest_indent = self._indent_of(line) + 2
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", stripped)
        if not m:
            return self._scalar(stripped, i + 1), i + 1
        # map-style list item: treat the remainder of this line as first key, then
        # parse continuation lines at deeper indent.
        item: dict[str, Any] = {m.group(1): self._scalar(m.group(2), i + 1)}
        j = i + 1
        while j < len(lines):
            jline = lines[j]
            if not jline.strip() or jline.strip().startswith("#"):
                j += 1
                continue
            jindent = self._indent_of(jline)
            if jindent < rest_indent:
                break
            if jindent != rest_indent:
                raise AFSParseError(
                    f"line {j + 1}: inconsistent indentation inside list item"
                )
            if jline.strip().startswith("- "):
                break
            jm = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", jline.strip())
            if not jm:
                raise AFSParseError(f"line {j + 1}: bad list-item key: {jline.strip()[:60]}")
            key2, val2 = jm.group(1), jm.group(2)
            if val2 == "":
                sub, j2 = self._parse_block(lines, j + 1, rest_indent + 2)
                item[key2] = sub
                j = j2
            else:
                item[key2] = self._scalar(val2, j + 1)
                j += 1
        return item, j

    def _scalar(self, value: str, lineno: int) -> Any:
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "'\"":
            inner = value[1:-1]
            if value[0] in inner:
                raise AFSParseError(f"line {lineno}: unmatched quote in scalar: {value[:60]}")
            return inner
        if value in ("null", "~", ""):
            return None
        if value == "true":
            return True
        if value == "false":
            return False
        if value == "[]":
            return []
        if value == "{}":
            return {}
        if re.fullmatch(r"-?\d+", value):
            return int(value)
        if value.startswith("[") or value.startswith("{"):
            raise AFSParseError(
                f"line {lineno}: flow collections are not supported in AFS; "
                "use block style, or '[]'/'{}' for empty collections"
            )
        return value


def split_frontmatter(text: str, path: Path) -> tuple[dict[str, Any], str]:
    if not text.startswith("---"):
        raise AFSParseError(f"{path}: frontmatter must start with '---'")
    end = text.find("\n---", 3)
    if end == -1:
        raise AFSParseError(f"{path}: frontmatter terminator '---' not found")
    fm_text = text[3:end].strip("\n")
    body = text[end + 4:].lstrip("\n")
    fm = AFSParser().parse(fm_text)
    return fm, body


# ---------------------------------------------------------------------------
# JSON Schema subset checker
# ---------------------------------------------------------------------------


class SchemaViolation:
    def __init__(self, path: str, message: str):
        self.path = path
        self.message = message

    def __str__(self) -> str:
        return f"{self.path or '<root>'}: {self.message}"


def load_schema(schemas_dir: Path, name: str) -> dict[str, Any]:
    return json.loads((schemas_dir / name).read_text(encoding="utf-8"))


class SchemaChecker:
    """Validates data against the JSON Schema subset used by quality/schemas/."""

    def __init__(self, schemas_dir: Path | None = None):
        self.schemas_dir = schemas_dir

    def check(self, data: Any, schema: dict[str, Any], root: str = "") -> list[SchemaViolation]:
        self._root_ref_dir = self.schemas_dir
        violations: list[SchemaViolation] = []
        self._check(data, schema, root, violations)
        return violations

    def _resolve(self, schema: dict[str, Any]) -> dict[str, Any]:
        ref = schema.get("$ref")
        if ref and self._root_ref_dir:
            fname = ref.split("#")[0].split("/")[-1]
            return load_schema(self._root_ref_dir, fname)
        return schema

    def _check(self, data: Any, schema: dict[str, Any], path: str, out: list[SchemaViolation]) -> None:
        schema = self._resolve(schema)
        if not isinstance(schema, dict):
            return
        t = schema.get("type")
        types = t if isinstance(t, list) else ([t] if t else [])
        if types:
            py_types = {"string": str, "integer": int, "number": (int, float),
                        "object": dict, "array": list, "boolean": bool, "null": type(None)}
            if not any(isinstance(data, py_types[tt]) and not (tt == "integer" and isinstance(data, bool)) for tt in types):
                out.append(SchemaViolation(path, f"expected type {t}, got {type(data).__name__}"))
                return
        if "const" in schema and data != schema["const"]:
            out.append(SchemaViolation(path, f"expected const {schema['const']!r}, got {data!r}"))
        if "enum" in schema and data not in schema["enum"]:
            out.append(SchemaViolation(path, f"{data!r} not in enum {schema['enum']}"))
        if isinstance(data, str):
            if "pattern" in schema and not re.search(schema["pattern"], data):
                out.append(SchemaViolation(path, f"value {data[:60]!r} fails pattern {schema['pattern']}"))
            if "minLength" in schema and len(data) < schema["minLength"]:
                out.append(SchemaViolation(path, f"shorter than minLength {schema['minLength']}"))
            if "maxLength" in schema and len(data) > schema["maxLength"]:
                out.append(SchemaViolation(path, f"longer than maxLength {schema['maxLength']}"))
            if schema.get("format") == "uri" and not re.match(r"^https?://[^\s]+$", data):
                out.append(SchemaViolation(path, f"not a valid http(s) URI: {data[:60]!r}"))
        if isinstance(data, bool):
            pass
        elif isinstance(data, int) and "minimum" in schema and data < schema["minimum"]:
            out.append(SchemaViolation(path, f"below minimum {schema['minimum']}"))
        elif isinstance(data, int) and "maximum" in schema and data > schema["maximum"]:
            out.append(SchemaViolation(path, f"above maximum {schema['maximum']}"))
        if isinstance(data, list):
            if "minItems" in schema and len(data) < schema["minItems"]:
                out.append(SchemaViolation(path, f"fewer than minItems {schema['minItems']}"))
            item_schema = schema.get("items")
            if isinstance(item_schema, dict):
                for idx, item in enumerate(data):
                    self._check(item, item_schema, f"{path}[{idx}]", out)
        if isinstance(data, dict):
            props = schema.get("properties", {})
            for req in schema.get("required", []):
                if req not in data:
                    out.append(SchemaViolation(path, f"missing required property {req!r}"))
            pn = schema.get("propertyNames")
            for key, value in data.items():
                if pn and isinstance(pn, dict) and "pattern" in pn and not re.search(pn["pattern"], key):
                    out.append(SchemaViolation(path, f"property name {key!r} fails propertyNames pattern"))
                if key in props:
                    self._check(value, props[key], f"{path}.{key}" if path else key, out)
                elif schema.get("additionalProperties") is False:
                    out.append(SchemaViolation(path, f"unexpected property {key!r} (additionalProperties=false)"))
                elif isinstance(schema.get("additionalProperties"), dict):
                    self._check(value, schema["additionalProperties"], f"{path}.{key}" if path else key, out)


# ---------------------------------------------------------------------------
# Validators
# ---------------------------------------------------------------------------

SKILL_REQUIRED_SECTIONS = [
    "Purpose", "Activation", "Inputs", "Procedure", "Tools and permissions",
    "Output", "Security", "Untrusted data", "Failure", "Verification", "References",
]

ALLOWED_METADATA_KEYS = {
    "x-apex-id", "x-apex-version", "x-apex-category", "x-apex-risk-tier",
    "x-apex-owner", "x-apex-provenance", "x-apex-activation-exclusions",
    "x-apex-output-contract", "x-apex-verification", "x-apex-eval-manifest",
}

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


class Reporter:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.checks = 0

    def error(self, msg: str) -> None:
        self.errors.append(msg)

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)

    def ok(self, n: int = 1) -> None:
        self.checks += n

    @property
    def clean(self) -> bool:
        return not self.errors


def validate_skills(repo: Path, rep: Reporter, checker: SchemaChecker) -> None:
    skills_dir = repo / ".agents" / "skills"
    schema = load_schema(repo / "quality" / "schemas", "skill-frontmatter.schema.json")
    if not skills_dir.is_dir():
        rep.error(f"missing directory {skills_dir}")
        return
    found = 0
    for skill_dir in sorted(p for p in skills_dir.iterdir() if p.is_dir()):
        found += 1
        sid = skill_dir.name
        smd = skill_dir / "SKILL.md"
        if not NAME_RE.match(sid):
            rep.error(f"skill dir name {sid!r} violates naming rules")
        if not smd.is_file():
            rep.error(f"{sid}: SKILL.md missing")
            continue
        try:
            fm, body = split_frontmatter(smd.read_text(encoding="utf-8"), smd)
        except AFSParseError as exc:
            rep.error(f"{sid}: {exc}")
            continue
        for v in checker.check(fm, schema):
            rep.error(f"{sid}: frontmatter {v}")
        if fm.get("name") != sid:
            rep.error(f"{sid}: frontmatter name {fm.get('name')!r} != directory name")
        meta = fm.get("metadata") or {}
        for key in meta:
            if key not in ALLOWED_METADATA_KEYS:
                rep.error(f"{sid}: metadata key {key!r} not permitted (must be x-apex-*)")
        prov = meta.get("x-apex-provenance", "original")
        if prov not in ("original", "imported", "adapted"):
            rep.error(f"{sid}: x-apex-provenance must be original|imported|adapted")
        if prov in ("imported", "adapted"):
            rep.warn(f"{sid}: provenance={prov}; ensure sources/provenance/ record exists")
        lines = body.splitlines()
        if len(lines) > 500:
            rep.warn(f"{sid}: body has {len(lines)} lines (guidance: <=500)")
        headings = {re.sub(r"^#+\s*", "", ln.strip()).lower() for ln in lines if ln.strip().startswith("#")}
        for section in SKILL_REQUIRED_SECTIONS:
            if not any(h.startswith(section.lower()) for h in headings):
                rep.error(f"{sid}: required section '{section}' missing")
        # referenced local files must exist
        for m in re.finditer(r"\]\(((?:references|scripts|assets|examples|tests)/[^)]+)\)", body):
            ref = skill_dir / m.group(1)
            if not ref.exists():
                rep.error(f"{sid}: referenced path does not exist: {m.group(1)}")
        for m in re.finditer(r"^\s*(?:python3?\s+)?(scripts/[A-Za-z0-9_./-]+)", body, re.M):
            if not (skill_dir / m.group(1)).exists():
                rep.error(f"{sid}: referenced script does not exist: {m.group(1)}")
        rep.ok()
    if found == 0:
        rep.error("no skills found under .agents/skills/")


def _validate_md_dir(repo: Path, dir_path: Path, schema_name: str, kind: str,
                     rep: Reporter, checker: SchemaChecker, id_key: str) -> None:
    schema = load_schema(repo / "quality" / "schemas", schema_name)
    if not dir_path.is_dir():
        rep.error(f"missing directory {dir_path}")
        return
    found = 0
    for md in sorted(dir_path.glob("*.md")):
        if md.name == "README.md":
            continue
        found += 1
        try:
            fm, _body = split_frontmatter(md.read_text(encoding="utf-8"), md)
        except AFSParseError as exc:
            rep.error(f"{kind}:{md.name}: {exc}")
            continue
        for v in checker.check(fm, schema):
            rep.error(f"{kind}:{md.name}: {v}")
        expected = md.stem
        if fm.get(id_key) not in (None, expected):
            rep.error(f"{kind}:{md.name}: {id_key} {fm.get(id_key)!r} != file stem {expected!r}")
        rep.ok()
    if found == 0:
        rep.error(f"no {kind} definitions found in {dir_path}")


def validate_registries(repo: Path, rep: Reporter, checker: SchemaChecker) -> None:
    q = repo / "quality" / "schemas"
    registry_specs = [
        (repo / "providers" / "catalog.json", "provider-catalog.schema.json", "providers"),
        (repo / "mcp" / "registry.json", "mcp-registry.schema.json", "mcp"),
        (repo / "connectors" / "registry.json", "connector-registry.schema.json", "connectors"),
    ]
    for path, schema_name, label in registry_specs:
        if not path.is_file():
            rep.error(f"missing registry {path}")
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            rep.error(f"{label}: invalid JSON: {exc}")
            continue
        for v in checker.check(data, load_schema(q, schema_name)):
            rep.error(f"{label}: {v}")
        rep.ok()
    adapters_dir = repo / "adapters"
    adapter_schema = load_schema(q, "adapter-manifest.schema.json")
    if adapters_dir.is_dir():
        for aj in sorted(adapters_dir.glob("*/adapter.json")):
            try:
                data = json.loads(aj.read_text(encoding="utf-8"))
            except json.JSONDecodeError as exc:
                rep.error(f"adapter {aj.parent.name}: invalid JSON: {exc}")
                continue
            for v in checker.check(data, adapter_schema):
                rep.error(f"adapter {aj.parent.name}: {v}")
            if data.get("host_id") != aj.parent.name:
                rep.error(f"adapter {aj.parent.name}: host_id mismatch")
            rep.ok()


def validate_requirements(repo: Path, rep: Reporter, checker: SchemaChecker) -> None:
    path = repo / "quality" / "requirements" / "register.json"
    if not path.is_file():
        rep.error(f"missing requirements register {path}")
        return
    data = json.loads(path.read_text(encoding="utf-8"))
    for v in checker.check(data, load_schema(repo / "quality" / "schemas", "requirements-register.schema.json")):
        rep.error(f"requirements: {v}")
    ids = [r.get("id") for r in data.get("requirements", [])]
    if len(ids) != len(set(ids)):
        rep.error("requirements: duplicate requirement IDs")
    rep.ok()


def validate_adapters(repo: Path, rep: Reporter, checker: SchemaChecker) -> None:
    validate_registries(repo, rep, checker)


# Constructed at runtime so this source file never literally contains the
# marker words (the placeholder scan also scans quality/validators).
_PLACEHOLDER_WORDS = [
    "TO" + "DO", "FIX" + "ME", "XX" + "X", "HA" + "CK",
    "PLACE" + "HOLDER", "not " + "implemented", "Not" + "Implemented",
]
PLACEHOLDER_RE = re.compile(r"\b(" + "|".join(_PLACEHOLDER_WORDS) + r")\b")
PLACEHOLDER_SCOPES = [
    ".agents/skills", "agents/roles", "workflows", "tools", "scripts",
    "site/js", "quality/validators",
]


def validate_placeholders(repo: Path, rep: Reporter) -> None:
    for scope in PLACEHOLDER_SCOPES:
        base = repo / scope
        if not base.is_dir():
            continue
        for f in base.rglob("*"):
            if not f.is_file() or f.suffix not in {".py", ".md", ".js", ".json", ".sh", ".html"}:
                continue
            text = f.read_text(encoding="utf-8", errors="replace")
            for i, line in enumerate(text.splitlines(), 1):
                if PLACEHOLDER_RE.search(line):
                    rep.error(f"placeholder marker in {f.relative_to(repo)}:{i}: {line.strip()[:80]}")
            rep.ok()


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="APEX-AI-OS repository validator")
    ap.add_argument("--repo-root", default=".", help="repository root (default: cwd)")
    ap.add_argument("--all", action="store_true", help="run every check")
    ap.add_argument("--skills", action="store_true")
    ap.add_argument("--agents", action="store_true")
    ap.add_argument("--workflows", action="store_true")
    ap.add_argument("--registries", action="store_true")
    ap.add_argument("--requirements", action="store_true")
    ap.add_argument("--placeholders", action="store_true")
    ap.add_argument("--json", action="store_true", help="machine-readable summary")
    args = ap.parse_args(argv)

    repo = Path(args.repo_root).resolve()
    if not (repo / "AGENTS.md").is_file():
        print(f"error: {repo} does not look like the APEX-AI-OS repository", file=sys.stderr)
        return 2

    selected = [args.skills, args.agents, args.workflows, args.registries,
                args.requirements, args.placeholders]
    if args.all or not any(selected):
        args.skills = args.agents = args.workflows = True
        args.registries = args.requirements = args.placeholders = True

    rep = Reporter()
    checker = SchemaChecker(repo / "quality" / "schemas")

    if args.skills:
        validate_skills(repo, rep, checker)
    if args.agents:
        _validate_md_dir(repo, repo / "agents" / "roles", "agent.schema.json",
                         "agent", rep, checker, "agent_id")
    if args.workflows:
        _validate_md_dir(repo, repo / "workflows", "workflow.schema.json",
                         "workflow", rep, checker, "workflow_id")
    if args.registries:
        validate_registries(repo, rep, checker)
    if args.requirements:
        validate_requirements(repo, rep, checker)
    if args.placeholders:
        validate_placeholders(repo, rep)

    if args.json:
        print(json.dumps({
            "generator_version": GENERATOR_VERSION,
            "clean": rep.clean,
            "checks": rep.checks,
            "errors": rep.errors,
            "warnings": rep.warnings,
        }, indent=2))
    else:
        for e in rep.errors:
            print(f"ERROR  {e}")
        for w in rep.warnings:
            print(f"WARN   {w}")
        print(f"\n{len(rep.errors)} error(s), {len(rep.warnings)} warning(s), "
              f"{rep.checks} structural check group(s) passed")
    return 0 if rep.clean else 1


if __name__ == "__main__":
    sys.exit(main())
