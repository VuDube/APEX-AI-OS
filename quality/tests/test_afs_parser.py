"""Unit tests for the AFS (APEX Frontmatter Subset) parser.

Positive, negative and boundary cases. Isolated unit tests using local
fixtures only (labelled per core/evidence-policy.md and the zero-mock
policy: these prove parser behaviour, nothing else).
"""
import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "quality" / "validators"))

from apex_validate import AFSParser, AFSParseError, split_frontmatter  # noqa: E402


class TestAFSParserPositive(unittest.TestCase):
    def setUp(self):
        self.p = AFSParser()

    def test_simple_scalars(self):
        doc = self.p.parse("name: foo\ndescription: bar baz\nlicense: MIT")
        self.assertEqual(doc, {"name": "foo", "description": "bar baz", "license": "MIT"})

    def test_quoted_scalars(self):
        doc = self.p.parse('a: "quoted value"\nb: \'single\'')
        self.assertEqual(doc["a"], "quoted value")
        self.assertEqual(doc["b"], "single")

    def test_null_and_bool(self):
        doc = self.p.parse("a: null\nb: true\nc: false")
        self.assertIsNone(doc["a"])
        self.assertTrue(doc["b"])
        self.assertFalse(doc["c"])

    def test_nested_map(self):
        doc = self.p.parse("outer:\n  inner: value\n  other: 2")  # 2 stays string
        self.assertEqual(doc["outer"], {"inner": "value", "other": 2})

    def test_list_of_scalars(self):
        doc = self.p.parse("items:\n  - one\n  - two\n  - three")
        self.assertEqual(doc["items"], ["one", "two", "three"])

    def test_metadata_map_with_dotted_values(self):
        text = "metadata:\n  x-apex-id: my-skill\n  x-apex-version: 1.0.0\n  x-apex-risk-tier: T1"
        doc = self.p.parse(text)
        self.assertEqual(doc["metadata"]["x-apex-id"], "my-skill")
        self.assertEqual(doc["metadata"]["x-apex-version"], "1.0.0")
        self.assertEqual(doc["metadata"]["x-apex-risk-tier"], "T1")

    def test_list_of_maps(self):
        text = "steps:\n  - id: step-1\n    action: do the thing\n    permission_tier: T1\n  - id: step-2\n    action: verify it"
        doc = self.p.parse(text)
        self.assertEqual(len(doc["steps"]), 2)
        self.assertEqual(doc["steps"][0]["id"], "step-1")
        self.assertEqual(doc["steps"][1]["action"], "verify it")

    def test_comments_and_blank_lines(self):
        doc = self.p.parse("# leading comment\n\nname: x  \n\n# trailing\n")
        self.assertEqual(doc, {"name": "x"})


class TestAFSParserNegative(unittest.TestCase):
    def setUp(self):
        self.p = AFSParser()

    def test_rejects_flow_collections(self):
        with self.assertRaises(AFSParseError):
            self.p.parse("items: [a, b, c]")

    def test_rejects_list_at_map_position(self):
        with self.assertRaises(AFSParseError):
            self.p.parse("- item\nkey: value")

    def test_rejects_unsupported_statement(self):
        with self.assertRaises(AFSParseError):
            self.p.parse("just text without colon")

    def test_rejects_inconsistent_indent(self):
        with self.assertRaises(AFSParseError):
            self.p.parse("outer:\n  a: 1\n   b: 2")

    def test_rejects_tabs(self):
        with self.assertRaises(AFSParseError):
            self.p.parse("outer:\n\ta: 1")


class TestSplitFrontmatter(unittest.TestCase):
    def _repo_fixture(self):
        return (REPO / "quality" / "tests" / "fixtures" / "valid-skill" / "SKILL.md").read_text(encoding="utf-8")

    def test_repo_fixture_parses(self):
        fm, body = split_frontmatter(self._repo_fixture(), Path("valid-skill/SKILL.md"))
        self.assertEqual(fm["name"], "valid-skill")
        self.assertEqual(fm["metadata"]["x-apex-provenance"], "original")
        self.assertIn("# valid-skill", body)

    def test_missing_terminator_raises(self):
        with self.assertRaises(AFSParseError):
            split_frontmatter("---\nname: x\nno terminator", Path("x"))

    def test_missing_opener_raises(self):
        with self.assertRaises(AFSParseError):
            split_frontmatter("name: x\n", Path("x"))

    def test_boundary_max_description_length_acceptable(self):
        # 1024 chars exactly (schema maxLength) parses fine
        long_desc = "d" * 1024
        fm, _ = split_frontmatter(f"---\nname: x\ndescription: {long_desc}\n---\nbody", Path("x"))
        self.assertEqual(len(fm["description"]), 1024)


if __name__ == "__main__":
    unittest.main()
