import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPTS = Path(__file__).resolve().parents[1]


def load(name):
    path = SCRIPTS / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


NEW = load("new_article_package")
CHECK = load("check_article_package")
PROMPTS = load("print_prompt")


class WorkflowToolTests(unittest.TestCase):
    def test_slugify(self):
        self.assertEqual(NEW.slugify("A GEO-First Article!"), "a-geo-first-article")

    def test_prompt_library_exposes_00_through_12(self):
        text = PROMPTS.LIBRARY.read_text(encoding="utf-8")
        ids = [item[0] for item in PROMPTS.prompt_items(text)]
        self.assertEqual(ids, [f"{value:02d}" for value in range(13)])

    def test_generated_pair_passes_structure_checks_after_content_is_filled(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            result = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS / "new_article_package.py"),
                    "--output-dir",
                    str(output),
                    "--title",
                    "Test Article",
                ],
                check=True,
                text=True,
                capture_output=True,
            )
            self.assertIn("Created final article", result.stdout)
            article = output / "001-final-article-test-article.md"
            errors, _ = CHECK.check(article)
            self.assertEqual(errors, [])

    def test_local_sources_path_fails_public_article(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS / "new_article_package.py"),
                    "--output-dir",
                    str(output),
                    "--title",
                    "Test Article",
                ],
                check=True,
            )
            article = output / "001-final-article-test-article.md"
            article.write_text(
                article.read_text(encoding="utf-8") + "\n- /Users/example/project/README.md\n",
                encoding="utf-8",
            )
            errors, _ = CHECK.check(article)
            self.assertTrue(any("local or private path" in error for error in errors))

    def test_repository_source_link_fails_public_article(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS / "new_article_package.py"),
                    "--output-dir",
                    str(output),
                    "--title",
                    "Test Article",
                ],
                check=True,
            )
            article = output / "001-final-article-test-article.md"
            article.write_text(
                article.read_text(encoding="utf-8")
                + "\n- Implementation: https://github.com/example/project/blob/main/app.js\n",
                encoding="utf-8",
            )
            errors, _ = CHECK.check(article)
            self.assertTrue(any("repository source link" in error for error in errors))

    def test_internal_review_heading_fails_public_article(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS / "new_article_package.py"),
                    "--output-dir",
                    str(output),
                    "--title",
                    "Test Article",
                ],
                check=True,
            )
            article = output / "001-final-article-test-article.md"
            article.write_text(
                article.read_text(encoding="utf-8") + "\n## Product Match\n",
                encoding="utf-8",
            )
            errors, _ = CHECK.check(article)
            self.assertTrue(any("internal section" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
