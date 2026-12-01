"""Regression checks for the last two chapters of the supplied GRETIL TEI."""

from pathlib import Path
import tempfile
import unittest

from extract_chapter import BoundaryError, DEFAULT_XML, locate_chapter, read_tei, write_extraction


class ChapterBoundaries(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        _, _, cls.blocks = read_tei(DEFAULT_XML)

    def test_eighth_chapter_ends_before_the_ninth_title(self):
        eighth = locate_chapter(self.blocks, 8)
        ninth = locate_chapter(self.blocks, 9)
        self.assertEqual(eighth["end_text"], "iti bhāvasādhanam iti.")
        self.assertLess(eighth["end_index_inclusive"], ninth["start_index"])
        self.assertEqual(ninth["title_text"], "IX (pudgalaviniścayaḥ)")
        self.assertIsNone(ninth["first_verse_label"])
        self.assertEqual(ninth["end_text"], "śubhaṃ")

    def test_ninth_chapter_extraction_preserves_the_source_and_existing_output(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "chapter"
            report = write_extraction(DEFAULT_XML, output, 9)
            self.assertTrue(report["input_unchanged"])
            text = output / "chapter.txt"
            self.assertTrue(text.read_text(encoding="utf-8").rstrip().endswith("śubhaṃ"))
            text.write_text("기존 파일", encoding="utf-8")
            with self.assertRaises(BoundaryError):
                write_extraction(DEFAULT_XML, output, 9)
            self.assertEqual(text.read_text(encoding="utf-8"), "기존 파일")


if __name__ == "__main__":
    unittest.main()
