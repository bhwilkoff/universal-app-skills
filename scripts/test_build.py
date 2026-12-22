#!/usr/bin/env python3
"""A template plugin is released only when its content changes."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("build", Path(__file__).with_name("build-from-template.py"))
build = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build)


class TemplatePlugin(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.src, self.out = Path(tmp.name) / "src", Path(tmp.name) / "out"
        (self.src / ".claude-plugin").mkdir(parents=True)
        (self.src / "agents").mkdir()
        (self.src / "tests").mkdir()
        (self.src / ".claude-plugin" / "plugin.json").write_text(json.dumps(
            {"name": "fleet", "version": "1.0.0", "description": "d"}))
        (self.src / "agents" / "builder.md").write_text("one")
        (self.src / "tests" / "test_x.py").write_text("x")

    def release(self):
        return build.copy_template_plugin(self.src, self.out, "L")["version"]

    def test_version_follows_content_only(self):
        self.assertEqual(self.release(), "1.0.0")
        self.assertEqual(self.release(), "1.0.0")
        (self.src / "tests" / "test_x.py").write_text("changed test")
        self.assertEqual(self.release(), "1.0.0")
        (self.src / "agents" / "builder.md").write_text("two")
        self.assertEqual(self.release(), "1.0.1")
        self.assertEqual(self.release(), "1.0.1")
        (self.src / "agents" / "builder.md").unlink()
        self.assertEqual(self.release(), "1.0.2")

    def test_tests_are_not_published(self):
        self.release()
        self.assertFalse((self.out / "tests").exists())


if __name__ == "__main__":
    unittest.main()
