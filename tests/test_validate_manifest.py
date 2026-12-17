import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "MANIFEST.yaml"


def read_manifest() -> str:
    return MANIFEST.read_text(encoding="utf-8")


class ManifestValidationTests(unittest.TestCase):
    def test_manifest_has_no_malformed_source_urls(self):
        text = read_manifest()
        malformed = re.findall(r"repository:\s+(hhttps://\S+)", text)
        self.assertEqual(malformed, [])

    def test_all_sources_have_provenance(self):
        text = read_manifest()
        required = ("source_commit:", "audited_at:", "license:", "compatibility:")
        source_section = text.split("sources:", 1)[1].split("policies:", 1)[0]
        source_ids = re.findall(r"^  - id:\s*(\S+)\s*$", source_section, re.MULTILINE)
        self.assertEqual(len(source_ids), 9)
        for source_id in source_ids:
            block = re.search(
                rf"  - id:\s*{re.escape(source_id)}\s*$([\s\S]*?)(?=^  - id:|\Z)",
                source_section,
                re.MULTILINE,
            )
            self.assertIsNotNone(block, source_id)
            for field in required:
                self.assertIn(field, block.group(1), f"{source_id}: {field}")


if __name__ == "__main__":
    unittest.main()
