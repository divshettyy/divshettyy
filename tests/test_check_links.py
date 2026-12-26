import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from check_links import check_file, extract, main  # noqa: E402


class TestCheckLinks(unittest.TestCase):
    def test_extract_and_relative_ok(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "RESUME.md").write_text("x")
            (root / "README.md").write_text(
                "[r](RESUME.md) [web](https://example.com) "
                "[m](mailto:a@b.c) [a](#top)")
            self.assertEqual(len(extract((root / "README.md").read_text())), 4)
            self.assertEqual(check_file(root / "README.md"), [])

    def test_missing_relative_fails(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "README.md").write_text("[gone](NOPE.md)")
            problems = check_file(root / "README.md")
            self.assertEqual(len(problems), 1)
            self.assertIn("NOPE.md", problems[0])

    def test_missing_input_fails(self):
        with tempfile.TemporaryDirectory() as td:
            self.assertEqual(main([str(Path(td) / "missing.md")]), 1)
            self.assertEqual(main([td]), 1)

    def test_profile_files_pass_offline(self):
        root = Path(__file__).resolve().parents[1]
        for name in ("README.md", "RESUME.md"):
            self.assertTrue((root / name).is_file(), name)
            self.assertEqual(check_file(root / name), [], name)


if __name__ == "__main__":
    unittest.main()
