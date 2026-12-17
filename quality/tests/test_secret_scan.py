"""Secret scanner tests: detects planted FAKE patterns, passes clean paths,
and honours the fixture exemption."""
import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts" / "security"))
sys.path.insert(0, str(REPO / "quality" / "tests" / "fixtures"))

from secret_scan import scan_text  # noqa: E402
from sample_credential_patterns import sample_text  # noqa: E402


class TestSecretScanDetection(unittest.TestCase):
    def test_detects_fake_github_token(self):
        findings = scan_text(sample_text(), "fixture")
        rules = {f["rule"] for f in findings}
        self.assertIn("github-token-classic", rules)

    def test_detects_aws_key_and_generic_assignment(self):
        findings = scan_text(sample_text(), "fixture")
        rules = {f["rule"] for f in findings}
        self.assertIn("aws-access-key", rules)
        self.assertIn("password-assignment", rules)

    def test_excerpts_are_redacted(self):
        findings = scan_text("token = ghp_" + "A1b2" * 10, "x.py")
        self.assertTrue(all("REDACTED" in f["excerpt"] or len(f["excerpt"]) <= 8 for f in findings))

    def test_clean_text_has_no_findings(self):
        text = "name: apex\ndescription: normal content with no credentials\n"
        self.assertEqual(scan_text(text, "clean.md"), [])

    def test_placeholder_style_assignments_not_flagged(self):
        text = "password: '<fill-from-secret-manager>'\napi_key = \"${ENV_VAR}\""
        self.assertEqual(scan_text(text, "clean.yml"), [])


class TestSecretScanRepoClean(unittest.TestCase):
    def test_repo_scan_via_subprocess_clean(self):
        import subprocess
        proc = subprocess.run(
            [sys.executable, str(REPO / "scripts" / "security" / "secret_scan.py"),
             "--repo-root", str(REPO)],
            capture_output=True, text=True, timeout=120)
        self.assertEqual(proc.returncode, 0,
                         f"repo scan found findings:\n{proc.stdout}\n{proc.stderr}")

    def test_targeted_path_scan_detects_runtime_pattern(self):
        """--paths mode detects a literal credential-like string written to a
        temp file (runtime value from the fixture module)."""
        import subprocess
        import tempfile
        with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False) as fh:
            fh.write(f"token = {sample_text().splitlines()[0].split('=', 1)[1].strip()}\n")
            tmp = fh.name
        try:
            proc = subprocess.run(
                [sys.executable, str(REPO / "scripts" / "security" / "secret_scan.py"),
                 "--repo-root", str(REPO), "--paths", tmp],
                capture_output=True, text=True, timeout=120)
            self.assertEqual(proc.returncode, 1, "targeted scan should detect the pattern")
            self.assertIn("github-token-classic", proc.stdout)
        finally:
            Path(tmp).unlink(missing_ok=True)

    def test_default_scan_skips_fixture_literals(self):
        """The fixtures directory is exempt from the default scan; since the
        fixture builds patterns at runtime, its source carries no literal
        token shapes and even --all stays clean."""
        import subprocess
        proc = subprocess.run(
            [sys.executable, str(REPO / "scripts" / "security" / "secret_scan.py"),
             "--repo-root", str(REPO), "--all"],
            capture_output=True, text=True, timeout=120)
        self.assertEqual(proc.returncode, 0, f"--all should be clean:\n{proc.stdout}")


if __name__ == "__main__":
    unittest.main()
