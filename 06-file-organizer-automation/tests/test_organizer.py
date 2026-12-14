
import unittest
import sys
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1])
)

from organizer import get_category


class TestFileOrganizer(unittest.TestCase):

    def test_document_category(self):
        self.assertEqual(
            get_category(".pdf"),
            "Documents"
        )

    def test_image_category(self):
        self.assertEqual(
            get_category(".jpg"),
            "Images"
        )

    def test_spreadsheet_category(self):
        self.assertEqual(
            get_category(".csv"),
            "Spreadsheets"
        )

    def test_code_category(self):
        self.assertEqual(
            get_category(".py"),
            "Code"
        )

    def test_unknown_extension(self):
        self.assertEqual(
            get_category(".unknown"),
            "Others"
        )

    def test_uppercase_extension(self):
        self.assertEqual(
            get_category(".PDF"),
            "Documents"
        )


if __name__ == "__main__":
    unittest.main()
