import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class CoreDocumentationTests(unittest.TestCase):
    def test_universal_instructions_are_short_and_link_specialists(self):
        text = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        self.assertLessEqual(len(text.splitlines()), 40)
        self.assertIn("docs/architecture.md", text)
        self.assertIn("skills/", text)

    def test_core_architecture_names_platform_boundary(self):
        text = (ROOT / "docs" / "architecture.md").read_text(encoding="utf-8")
        for phrase in ("Universal Core", "Platform Adapters", "Project Template"):
            self.assertIn(phrase, text)

    def test_skill_catalog_requires_task_based_activation(self):
        text = (ROOT / "skills" / "README.md").read_text(encoding="utf-8")
        self.assertIn("Load by relevance", text)
        for skill in ("repository-understanding", "issue-implementation", "code-review"):
            self.assertIn(skill, text)


if __name__ == "__main__":
    unittest.main()
