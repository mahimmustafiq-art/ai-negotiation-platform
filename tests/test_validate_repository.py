import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from validate_repository import REQUIRED_FILES, validate_repository


class RepositoryValidatorTests(unittest.TestCase):
    def make_repository(self, root: Path) -> None:
        for filename in REQUIRED_FILES:
            (root / filename).write_text("# Test document\n", encoding="utf-8")

    def test_valid_repository_passes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_repository(root)
            self.assertEqual(validate_repository(root), [])

    def test_missing_required_document_is_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_repository(root)
            (root / REQUIRED_FILES[1]).unlink()
            errors = validate_repository(root)
            self.assertTrue(any("Missing required document" in e for e in errors))

    def test_broken_local_link_is_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_repository(root)
            readme = root / "README.md"
            readme.write_text("[Missing](missing.md)\n", encoding="utf-8")
            errors = validate_repository(root)
            self.assertTrue(any("broken local link" in e for e in errors))

    def test_links_inside_code_fences_are_ignored(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_repository(root)
            readme = root / "README.md"
            readme.write_text(
                "```markdown\n[Example](not-a-real-file.md)\n```\n",
                encoding="utf-8",
            )
            self.assertEqual(validate_repository(root), [])

    def test_unclosed_code_fence_is_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_repository(root)
            (root / "README.md").write_text("```python\nprint('test')\n", encoding="utf-8")
            errors = validate_repository(root)
            self.assertTrue(any("unclosed fenced code block" in e for e in errors))

    def test_obsolete_benchmark_filename_is_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_repository(root)
            (root / "AI_Negotiation_Platform_Benchmark_Summary.md.txt").write_text(
                "old file", encoding="utf-8"
            )
            errors = validate_repository(root)
            self.assertTrue(any("Obsolete benchmark filename" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
