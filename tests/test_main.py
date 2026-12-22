import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import main


class TestPajamasExcuse(unittest.TestCase):
    def test_line_length_in_gate(self):
        self.assertGreaterEqual(len(main.LINE), 1)
        self.assertLessEqual(len(main.LINE), 200)
        self.assertGreaterEqual(len(main.LINE), 120)
        self.assertLessEqual(len(main.LINE), 190)

    def test_single_line_no_surrounding_quotes(self):
        self.assertNotIn("\n", main.LINE)
        self.assertNotIn("\r", main.LINE)
        self.assertFalse(main.LINE.startswith(('"', "'")))
        self.assertFalse(main.LINE.endswith(('"', "'")))
        self.assertEqual(main.LINE, main.LINE.strip())

    def test_line_txt_matches(self):
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        with open(os.path.join(root, "line.txt"), encoding="utf-8") as handle:
            self.assertEqual(handle.read().strip(), main.LINE)

    def test_main_writes_exactly_the_line_utf8(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = os.path.join(tmp, "nested", "entry.txt")
            returned = main.write_entry(target)
            self.assertEqual(returned, target)
            with open(target, "rb") as handle:
                raw = handle.read()
            text = raw.decode("utf-8")
            self.assertEqual(text, main.LINE + "\n")
            self.assertEqual(text.strip().splitlines(), [main.LINE])

    def test_default_output_is_output_entry_txt(self):
        self.assertEqual(main.DEFAULT_OUTPUT, "/output/entry.txt")

    def test_excuse_is_about_pajamas_all_day(self):
        lowered = main.LINE.lower()
        self.assertIn("pajamas", lowered)
        self.assertIn("noon", lowered)
        self.assertIn("dinner", lowered)


if __name__ == "__main__":
    unittest.main()
