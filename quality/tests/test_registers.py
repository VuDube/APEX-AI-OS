"""Requirements register and adapter declaration validation tests."""
import json
import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "quality" / "validators"))

from apex_validate import Reporter, SchemaChecker  # noqa: E402


class TestRequirementsRegister(unittest.TestCase):
    def test_register_valid_against_schema(self):
        rep = Reporter()
        checker = SchemaChecker(REPO / "quality" / "schemas")
        from apex_validate import validate_requirements
        validate_requirements(REPO, rep, checker)
        self.assertEqual(rep.errors, [], f"register errors: {rep.errors}")

    def test_mandatory_criteria_mapped(self):
        data = json.loads((REPO / "quality" / "requirements" / "register.json").read_text())
        ids = {r["id"] for r in data["requirements"]}
        # spot-check coverage of the major acceptance sections
        for expected in ("REQ-001", "REQ-003", "REQ-004", "REQ-008", "REQ-012",
                         "REQ-016", "REQ-017", "REQ-019"):
            self.assertIn(expected, ids)
        # every requirement has a verification method
        for r in data["requirements"]:
            self.assertTrue(len(r["verification_method"]) >= 5, r["id"])

    def test_statuses_use_vocabulary(self):
        allowed = {"not_started", "planned", "in_progress", "blocked", "failed",
                   "implemented_unverified", "schema_validated", "integration_tested",
                   "device_tested", "verified", "released", "installed",
                   "deprecated", "unsupported"}
        data = json.loads((REPO / "quality" / "requirements" / "register.json").read_text())
        for r in data["requirements"]:
            self.assertIn(r["status"], allowed, r["id"])


class TestAdapterDeclarations(unittest.TestCase):
    def test_all_15_adapters_valid(self):
        rep = Reporter()
        checker = SchemaChecker(REPO / "quality" / "schemas")
        from apex_validate import validate_registries
        validate_registries(REPO, rep, checker)
        self.assertEqual(rep.errors, [], f"adapter/registry errors: {rep.errors}")

    def test_adapter_statuses_honest(self):
        allowed = {"not_assessed", "planned", "implemented", "schema_validated",
                   "integration_tested", "device_tested", "deprecated", "unsupported"}
        for aj in (REPO / "adapters").glob("*/adapter.json"):
            data = json.loads(aj.read_text())
            self.assertIn(data["status"], allowed, aj)
            # honesty: nothing may claim integration/device tested at foundation
            self.assertIn(data["status"], {"not_assessed", "planned", "implemented"},
                          f"{aj} claims more than foundation evidence allows")


if __name__ == "__main__":
    unittest.main()
