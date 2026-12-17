"""Validator behaviour tests: positive/negative/boundary on skill validation
and schema checking, using isolated fixtures."""
import json
import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "quality" / "validators"))

from apex_validate import (  # noqa: E402
    Reporter,
    SchemaChecker,
    validate_skills,
)
from apex_validate import AFSParser, AFSParseError  # noqa: E402


class TestSkillValidation(unittest.TestCase):
    def setUp(self):
        self.repo = REPO
        self.rep = Reporter()
        self.checker = SchemaChecker(self.repo / "quality" / "schemas")

    def test_real_repo_skills_validate_clean(self):
        validate_skills(self.repo, self.rep, self.checker)
        self.assertEqual(self.rep.errors, [], f"unexpected errors: {self.rep.errors}")

    def test_fixture_valid_skill_would_pass_core_rules(self):
        fm_text = (self.repo / "quality/tests/fixtures/valid-skill/SKILL.md").read_text(encoding="utf-8")
        fm, body = None, None
        from apex_validate import split_frontmatter
        fm, body = split_frontmatter(fm_text, Path("valid-skill/SKILL.md"))
        schema = json.loads((self.repo / "quality/schemas/skill-frontmatter.schema.json").read_text())
        violations = self.checker.check(fm, schema)
        self.assertEqual(violations, [], f"fixture should be clean: {violations}")
        # required sections present
        import re
        headings = {re.sub(r"^#+\s*", "", ln.strip()).lower() for ln in body.splitlines() if ln.strip().startswith("#")}
        for section in ("purpose", "activation", "procedure", "verification", "references"):
            self.assertTrue(any(h.startswith(section) for h in headings), f"missing {section}")

    def test_fixture_invalid_skill_would_fail(self):
        from apex_validate import split_frontmatter
        fm_text = (self.repo / "quality/tests/fixtures/invalid-skill/SKILL.md").read_text(encoding="utf-8")
        fm, _body = split_frontmatter(fm_text, Path("invalid-skill/SKILL.md"))
        schema = json.loads((self.repo / "quality/schemas/skill-frontmatter.schema.json").read_text())
        violations = self.checker.check(fm, schema)
        # forbidden metadata key + bogus provenance outside enum domain -> schema must flag the key
        self.assertTrue(any("x-apex-custom-key" in str(v) for v in violations),
                        f"expected propertyNames violation, got: {violations}")

    def test_boundary_name_length(self):
        """name at 64 chars parses; 65 is impossible per pattern anyway (dir limit)."""
        p = AFSParser()
        name64 = "a" * 64
        doc = p.parse(f"name: {name64}\ndescription: ok")
        self.assertEqual(doc["name"], name64)


class TestSchemaCheckerBasics(unittest.TestCase):
    def setUp(self):
        self.c = SchemaChecker(None)

    def test_required_missing(self):
        schema = {"type": "object", "required": ["a"], "properties": {"a": {"type": "string"}}}
        v = self.c.check({}, schema)
        self.assertTrue(any("a" in str(x) for x in v))

    def test_additional_properties_false(self):
        schema = {"type": "object", "properties": {"a": {"type": "string"}}, "additionalProperties": False}
        v = self.c.check({"a": "x", "b": "y"}, schema)
        self.assertTrue(any("b" in str(x) for x in v))

    def test_pattern_enforced(self):
        schema = {"type": "string", "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"}
        self.assertEqual(self.c.check("valid-name", schema), [])
        self.assertNotEqual(self.c.check("Bad_Name", schema), [])

    def test_enum_and_const(self):
        self.assertNotEqual(self.c.check("T9", {"enum": ["T0", "T1"]}), [])
        self.assertNotEqual(self.c.check("other", {"const": "fixed"}), [])

    def test_integer_bounds(self):
        schema = {"type": "integer", "minimum": 1, "maximum": 10}
        self.assertEqual(self.c.check(5, schema), [])
        self.assertNotEqual(self.c.check(0, schema), [])
        self.assertNotEqual(self.c.check(11, schema), [])

    def test_uri_format(self):
        schema = {"type": "string", "format": "uri"}
        self.assertEqual(self.c.check("https://example.com/x", schema), [])
        self.assertNotEqual(self.c.check("ftp://nope", schema), [])


if __name__ == "__main__":
    unittest.main()
