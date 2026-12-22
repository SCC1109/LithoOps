import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from lab import probe, demo


class Lab(unittest.TestCase):
    def test_recovery(self):
        with TemporaryDirectory() as tmp:
            self.assertEqual(demo(Path(tmp)), 0)

    def test_bad_mode(self):
        with TemporaryDirectory() as tmp:
            file = Path(tmp) / "bad.json"
            file.write_text('{"schema":2,"mode":"other"}')
            self.assertEqual(probe(file)[:2], (False, ["ERROR INVALID_MODE expected=simulation"]))

    def test_missing_file(self):
        self.assertFalse(probe("absent.json")[0])
