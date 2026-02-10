import tempfile
import unittest
from pathlib import Path

from markdown_local_link_checker.checker import find_broken_links


class TestBrokenLinks(unittest.TestCase):
    def test_detects_missing_file(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "README.md").write_text("[x](missing.md)\n", encoding="utf-8")
            broken = find_broken_links(str(root))
            self.assertEqual(len(broken), 1)


if __name__ == "__main__":
    unittest.main()
