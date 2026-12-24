import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

script = Path(__file__).resolve().parents[1] / "scripts" / "validate_plugin.py"
spec = importlib.util.spec_from_file_location("validate_plugin", script)
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


class ValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / ".codex-plugin").mkdir()
        (self.root / "skills/example").mkdir(parents=True)
        (self.root / ".codex-plugin/plugin.json").write_text(json.dumps({
            "name": "example", "version": "1.0.0", "description": "Example",
            "skills": "./skills/", "interface": {"displayName": "Example"}
        }))
        self.skill = self.root / "skills/example/SKILL.md"
        self.skill.write_text("---\nname: example\ndescription: Example workflow.\n---\nRun the workflow.\n")

    def test_valid_plugin(self):
        self.assertEqual(validator.validate(self.root), [])

    def test_missing_description(self):
        self.skill.write_text("---\nname: example\n---\nRun the workflow.\n")
        self.assertTrue(any("missing description" in e for e in validator.validate(self.root)))

    def test_mismatched_name(self):
        self.skill.write_text("---\nname: other\ndescription: Example.\n---\n")
        self.assertTrue(any("differs from directory" in e for e in validator.validate(self.root)))


if __name__ == "__main__":
    unittest.main()
