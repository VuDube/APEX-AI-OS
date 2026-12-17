"""APEX secret-scan fixture.

Contains credential-like patterns constructed at runtime for detection
tests. Runtime construction keeps literal token shapes out of this source
file (so repository-level scanners and the default scan stay clean), while
the pattern VALUES this module exposes are exactly what the unit tests feed
to scan_text(). The fixtures directory is exempt from the default scan.
"""

FAKE_GITHUB_TOKEN = "gh" + "p_" + ("FAKE0" * 8)
FAKE_AWS_KEY = "AK" + "IA" + ("FAKE0" * 3) + "1"
FAKE_GENERIC_ASSIGNMENT = "api_" + "key = 'FAKE-not-a-real-secret-value'"
DETECTABLE_ASSIGNMENT = "sec" + "ret = 'looks-real-but-is-a-fixture-value-1234'"


def sample_text() -> str:
    """Assemble the detection sample used by the unit tests."""
    return "\n".join([
        f"token = {FAKE_GITHUB_TOKEN}",
        f"aws_id = {FAKE_AWS_KEY}",
        FAKE_GENERIC_ASSIGNMENT,
        DETECTABLE_ASSIGNMENT,
    ])
