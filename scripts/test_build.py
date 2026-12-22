#!/usr/bin/env python3
"""A template plugin is released only when its content changes."""
import contextlib
import importlib.util
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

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

    def build_from(self, test_body):
        """Run the whole build against a template whose plugin has this test."""
        template, root = self.src.parent / "template", self.src.parent / "market"
        (template / ".claude" / "skills").mkdir(parents=True, exist_ok=True)
        shutil.copytree(self.src, template / "fleet-plugin", dirs_exist_ok=True)
        (template / "fleet-plugin" / "tests" / "test_x.py").write_text(test_body)
        root.mkdir(exist_ok=True)
        (root / "LICENSE").write_text("L")
        (root / "groups.json").write_text(json.dumps({
            "plugin_defaults": {"category": "c"}, "plugins": [],
            "marketplace": {"name": "m", "owner": {}, "description": "d"},
            "template_plugins": [{"name": "fleet", "folder": "fleet-plugin"}]}))
        with mock.patch.object(build, "ROOT", root), mock.patch.object(sys, "argv", ["b", str(template)]), \
                contextlib.redirect_stdout(io.StringIO()):
            return build.main(), root

    def test_failing_plugin_tests_publish_nothing(self):
        case = "import unittest\nclass T(unittest.TestCase):\n    def test_a(self):\n        self.assertTrue({})\n"
        for body in (case.format(False), "x = 1\n", "raise RuntimeError\n"):
            code, root = self.build_from(body)
            self.assertEqual(code, 1, body)
            self.assertFalse((root / "plugins").exists() or (root / ".claude-plugin").exists(), body)
        code, root = self.build_from(case.format(True))
        self.assertEqual(code, 0)
        self.assertTrue((root / "plugins" / "fleet" / "agents" / "builder.md").is_file())

    def test_tests_are_not_published(self):
        self.release()
        self.assertFalse((self.out / "tests").exists())


if __name__ == "__main__":
    unittest.main()
