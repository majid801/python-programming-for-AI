import pandas as pd

from modules.exceptions import DatasetNotFoundError
from modules.validator import validate_dataset_name, validate_records


class DatasetManager:
    def __init__(self, file_handler, storage_file="datasets.json"):
        self.file_handler = file_handler
        self.storage_file = storage_file
        self.datasets = {}

    def add_dataset(self, name, records):
        name = validate_dataset_name(name)
        validate_records(records)
        if name in self.datasets:
            raise ValueError(f"Dataset '{name}' already exists.")
        self.datasets[name] = pd.DataFrame(records)
        self.save()

    def list_datasets(self):
        return sorted(self.datasets.keys())

    def get_dataset(self, name):
        if name not in self.datasets:
            raise DatasetNotFoundError(f"Dataset '{name}' was not found.")
        return self.datasets[name].copy()

    def delete_dataset(self, name):
        if name not in self.datasets:
            raise DatasetNotFoundError(f"Dataset '{name}' was not found.")
        del self.datasets[name]
        self.save()

    def save(self):
        data = {
            name: frame.to_dict(orient="records")
            for name, frame in self.datasets.items()
        }
        self.file_handler.save_json(self.storage_file, data)

    def load(self):
        saved_data = self.file_handler.load_json(self.storage_file)
        loaded = {}
        for name, records in saved_data.items():
            clean_name = validate_dataset_name(name)
            validate_records(records)
            loaded[clean_name] = pd.DataFrame(records)
        self.datasets = loaded
