"""Catalogue builder tests: determinism (byte-identical rebuilds) and
content correctness against canonical sources."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "tools" / "catalog-builder"))
sys.path.insert(0, str(REPO / "quality" / "validators"))

import build_catalog  # noqa: E402


class TestCatalogBuilder(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = build_catalog.build(REPO)

    def test_expected_documents(self):
        expected = {"catalog/skills.json", "catalog/agents.json", "catalog/workflows.json",
                    "catalog/catalog.json", "catalog/categories.json",
                    "catalog/compatibility.json", "catalog/build-manifest.json"}
        self.assertEqual(set(self.result.keys()), expected)

    def test_seed_capability_counts(self):
        skills = self.result["catalog/skills.json"]["items"]
        agents = self.result["catalog/agents.json"]["items"]
        workflows = self.result["catalog/workflows.json"]["items"]
        self.assertEqual(len(skills), 6, f"expected 6 seed skills, got {len(skills)}")
        self.assertEqual(len(agents), 11, f"expected 11 agents, got {len(agents)}")
        self.assertEqual(len(workflows), 7, f"expected 7 workflows, got {len(workflows)}")

    def test_skill_ids_are_seed_set(self):
        ids = {s["id"] for s in self.result["catalog/skills.json"]["items"]}
        self.assertEqual(ids, {
            "product-discovery-requirements", "repository-forensic-audit",
            "skill-validation-provenance", "software-implementation-planning",
            "code-review-test-planning", "android-release-verification"})

    def test_entries_carry_sha256_and_provenance(self):
        for item in self.result["catalog/catalog.json"]["items"]:
            self.assertRegex(item["content_sha256"], r"^[0-9a-f]{64}$")
            self.assertEqual(item["provenance"], "original")

    def test_compatibility_honest_not_assessed(self):
        """Host-level matrix: 15 hosts, all not_assessed at foundation;
        capability items carry no per-host arrays (they inherit the matrix)."""
        comp = self.result["catalog/compatibility.json"]["items"]
        self.assertEqual(len(comp), 15)
        for entry in comp:
            self.assertEqual(entry["status"], "not_assessed")
        catalog_doc = self.result["catalog/catalog.json"]
        self.assertEqual(catalog_doc["compatibility_ref"], "compatibility.json")
        self.assertEqual(len(catalog_doc["hosts_order"]), 15)
        for item in catalog_doc["items"]:
            self.assertNotIn("compatibility", item)

    def test_determinism_same_tree_same_bytes(self):
        r2 = build_catalog.build(REPO)
        for key in self.result:
            a = json.dumps(self.result[key], indent=2, ensure_ascii=False)
            b = json.dumps(r2[key], indent=2, ensure_ascii=False)
            self.assertEqual(a, b, f"non-deterministic output for {key}")

    def test_no_wallclock_timestamp_by_default(self):
        self.assertNotIn("generated_at", self.result["catalog/catalog.json"])
        self.assertNotIn("generated_at", self.result["catalog/build-manifest.json"])

    def test_manifest_lists_inputs_with_hashes(self):
        manifest = self.result["catalog/build-manifest.json"]
        self.assertTrue(len(manifest["inputs"]) > 0)
        for entry in manifest["inputs"]:
            self.assertRegex(entry["sha256"], r"^[0-9a-f]{64}$")

    def test_registries_counted_as_zero(self):
        counts = self.result["catalog/catalog.json"]["counts"]
        self.assertEqual(counts["provider_records"], 0)
        self.assertEqual(counts["mcp_entries"], 0)
        self.assertEqual(counts["connector_entries"], 0)


if __name__ == "__main__":
    unittest.main()
