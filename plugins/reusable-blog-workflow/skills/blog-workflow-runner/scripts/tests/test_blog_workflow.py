import importlib.util
import os
import tempfile
import unittest
from argparse import Namespace
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "blog_workflow.py"
SPEC = importlib.util.spec_from_file_location("blog_workflow", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class BlogWorkflowRunnerTests(unittest.TestCase):
    def args(self, project, **overrides):
        values = {
            "action": "run",
            "project": project,
            "topic": None,
            "goal": None,
            "reader": None,
            "project_config": None,
            "publishing_config": None,
            "final_article": None,
            "publish": False,
            "dry_run": True,
            "model": None,
            "codex_bin": "codex",
            "sandbox": "workspace-write",
        }
        values.update(overrides)
        return Namespace(**values)

    def test_run_without_topic_requests_recommendations(self):
        with tempfile.TemporaryDirectory() as directory:
            args = self.args(Path(directory))
            prompt = MODULE.resolve_inputs(args)
            self.assertIn("I do not have a topic yet", prompt)
            self.assertIn("Do not modify website files", prompt)

    def test_publish_flag_adds_explicit_authorization(self):
        with tempfile.TemporaryDirectory() as directory:
            args = self.args(Path(directory), publish=True)
            prompt = MODULE.resolve_inputs(args)
            self.assertIn("explicitly authorized this with --publish", prompt)

    def test_run_preserves_full_workflow_contract(self):
        with tempfile.TemporaryDirectory() as directory:
            args = self.args(Path(directory))
            prompt = MODULE.resolve_inputs(args)
            self.assertIn("complete B0-B6 article run", prompt)
            self.assertIn("all eight review layers", prompt)
            self.assertIn("paired audit", prompt.lower())
            self.assertIn("validate the local article package", prompt)

    def test_article_requires_project_config(self):
        with tempfile.TemporaryDirectory() as directory:
            args = self.args(Path(directory), action="article")
            with self.assertRaisesRegex(RuntimeError, "project config not found"):
                MODULE.resolve_inputs(args)

    def test_latest_final_article_prefers_newest(self):
        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory)
            older = project / "skill/test/test-001-one/final-one.md"
            newer = project / "skill/test/test-002-two/final-two.md"
            older.parent.mkdir(parents=True)
            newer.parent.mkdir(parents=True)
            older.write_text("older", encoding="utf-8")
            newer.write_text("newer", encoding="utf-8")
            os.utime(older, (1, 1))
            os.utime(newer, (2, 2))
            self.assertEqual(MODULE.latest_final_article(project), newer)


if __name__ == "__main__":
    unittest.main()
