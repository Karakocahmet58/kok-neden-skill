import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from check_update import endings, matches  # noqa: E402

TLDS = endings()


class CheckUpdateTest(unittest.TestCase):
    def test_sentence_breaks_that_read_as_addresses(self):
        for line in ("### 5. Doğrula", "4. **Build the signature**", "**Works while loading.** Name it", "see [notes](notes.md)"):
            with self.subTest(line=line):
                self.assertTrue(matches(line, TLDS))

    def test_ordinary_lines_pass(self):
        for line in ("## 1. Araştır", "Kodu ver. Hata sürerse araştırmaya geç.", "No full stop here"):
            with self.subTest(line=line):
                self.assertEqual(matches(line, TLDS), [])


if __name__ == "__main__":
    unittest.main()
