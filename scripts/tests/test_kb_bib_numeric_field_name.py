"""Regression: a BibTeX field/entry-type name must start with a letter."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kb"))
import common


class NumericFieldNameTests(unittest.TestCase):
    def test_numeric_field_name_rejected(self):
        with self.assertRaises(ValueError):
            common.parse_bib_fields("123 = {x}, title = {T}")

    def test_underscore_and_hyphen_field_names_rejected(self):
        for body in ("_title = {T}", "-title = {T}"):
            with self.assertRaises(ValueError, msg=body):
                common.parse_bib_fields(body)

    def test_numeric_entry_type_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            bib = Path(tmp) / "refs.bib"
            bib.write_text("@123{Key2020, title = {T}}\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                common.load_bib_entries(bib)

    def test_letter_first_names_still_parse(self):
        fields = common.parse_bib_fields(
            "title2 = {T}, archive-prefix = {arXiv}, primary_class = {cs}")
        self.assertEqual(fields["title2"], "T")
        self.assertEqual(fields["archive-prefix"], "arXiv")

    def test_committed_bib_still_loads(self):
        self.assertEqual(len(common.load_bib_entries()), 105)


if __name__ == "__main__":
    unittest.main()
