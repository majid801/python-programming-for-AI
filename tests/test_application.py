import tempfile
import unittest
from pathlib import Path

from modules.analyzer import DatasetAnalyzer
from modules.dataset_manager import DatasetManager
from modules.exceptions import DatasetNotFoundError, ValidationError
from modules.file_handler import FileHandler
from modules.validator import validate_dataset_name, validate_records


SAMPLE_RECORDS = [
    {"name": "Asha", "age": 21, "score": 82},
    {"name": "Ravi", "age": 22, "score": 91},
    {"name": "Mina", "age": 20, "score": 76},
]


class ValidatorTests(unittest.TestCase):
    def test_valid_name(self):
        self.assertEqual(validate_dataset_name(" Students "), "Students")

    def test_empty_name_rejected(self):
        with self.assertRaises(ValidationError):
            validate_dataset_name(" ")

    def test_valid_records(self):
        self.assertTrue(validate_records(SAMPLE_RECORDS))

    def test_invalid_records_rejected(self):
        with self.assertRaises(ValidationError):
            validate_records([{"name": "Asha"}])


class DatasetManagerTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        root = Path(self.temp_dir.name)
        handler = FileHandler(root / "data", root / "output")
        self.manager = DatasetManager(handler)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_and_get_dataset(self):
        self.manager.add_dataset("Students", SAMPLE_RECORDS)
        frame = self.manager.get_dataset("Students")
        self.assertEqual(len(frame), 3)
        self.assertEqual(self.manager.list_datasets(), ["Students"])

    def test_duplicate_dataset_rejected(self):
        self.manager.add_dataset("Students", SAMPLE_RECORDS)
        with self.assertRaises(ValueError):
            self.manager.add_dataset("Students", SAMPLE_RECORDS)

    def test_missing_dataset_rejected(self):
        with self.assertRaises(DatasetNotFoundError):
            self.manager.get_dataset("Missing")

    def test_delete_dataset(self):
        self.manager.add_dataset("Students", SAMPLE_RECORDS)
        self.manager.delete_dataset("Students")
        self.assertEqual(self.manager.list_datasets(), [])

    def test_data_persists_after_reload(self):
        self.manager.add_dataset("Students", SAMPLE_RECORDS)
        new_manager = DatasetManager(self.manager.file_handler)
        new_manager.load()
        self.assertEqual(len(new_manager.get_dataset("Students")), 3)


class AnalyzerTests(unittest.TestCase):
    def test_summary_and_statistics(self):
        import pandas as pd

        frame = pd.DataFrame(SAMPLE_RECORDS)
        analyzer = DatasetAnalyzer()
        summary = analyzer.summary(frame)
        stats = analyzer.numeric_statistics(frame)
        self.assertEqual(summary["rows"], 3)
        self.assertIn("median", stats.columns)


if __name__ == "__main__":
    unittest.main()
