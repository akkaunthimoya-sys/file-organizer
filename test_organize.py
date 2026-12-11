import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from organize import organize


class OrganizeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def run_organize(self, apply=False):
        with contextlib.redirect_stdout(io.StringIO()):
            organize(self.root, apply=apply)

    def test_preview_does_not_move_files(self):
        source = self.root / "document.TXT"
        source.write_text("hello")
        self.run_organize()
        self.assertTrue(source.exists())
        self.assertFalse((self.root / "txt").exists())

    def test_apply_organizes_and_skips_hidden_files(self):
        (self.root / "photo.JPG").write_text("image")
        (self.root / "notes").write_text("text")
        (self.root / ".hidden").write_text("secret")
        self.run_organize(apply=True)
        self.assertEqual((self.root / "jpg" / "photo.JPG").read_text(), "image")
        self.assertEqual((self.root / "no-extension" / "notes").read_text(), "text")
        self.assertTrue((self.root / ".hidden").exists())

    def test_existing_target_is_not_overwritten(self):
        (self.root / "txt").mkdir()
        (self.root / "txt" / "report.txt").write_text("existing")
        (self.root / "report.txt").write_text("new")
        self.run_organize(apply=True)
        self.assertEqual((self.root / "txt" / "report.txt").read_text(), "existing")
        self.assertEqual((self.root / "report.txt").read_text(), "new")


if __name__ == "__main__":
    unittest.main()
