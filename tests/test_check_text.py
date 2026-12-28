import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from check_text import RULES  # noqa: E402

INSTALL = re.compile(RULES["install or download step"])


class InstallRuleTest(unittest.TestCase):
    def test_discount_words_are_allowed(self):
        for word in ("indirim", "indirimli", "indirimler", "indirimde", "sepet-indirim"):
            with self.subTest(word=word):
                self.assertIsNone(INSTALL.search(f"yeni {word} kuralı"))

    def test_download_words_are_flagged(self):
        for word in ("indir", "indirin", "indirme", "indirmek", "indirilen", "indirip", "indirebilir",
                     "kurulum", "install", "reinstall", "downloaded", "git clone"):
            with self.subTest(word=word):
                self.assertIsNotNone(INSTALL.search(f"önce {word} adımı"))


if __name__ == "__main__":
    unittest.main()
