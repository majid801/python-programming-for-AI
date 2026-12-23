import json
from pathlib import Path

import pandas as pd

from modules.exceptions import DatasetError


class FileHandler:
    def __init__(self, data_dir="data", output_dir="output"):
        self.data_dir = Path(data_dir)
        self.output_dir = Path(output_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def load_json(self, filename):
        path = self.data_dir / filename
        if not path.exists():
            return {}
        try:
            with path.open("r", encoding="utf-8") as file:
                data = json.load(file)
        except (OSError, json.JSONDecodeError) as error:
            raise DatasetError(f"Could not read {path}: {error}") from error
        if not isinstance(data, dict):
            raise DatasetError("The saved JSON file must contain an object.")
        return data

    def save_json(self, filename, data):
        path = self.data_dir / filename
        try:
            with path.open("w", encoding="utf-8") as file:
                json.dump(data, file, indent=4, ensure_ascii=False)
        except (OSError, TypeError) as error:
            raise DatasetError(f"Could not save {path}: {error}") from error
        return path

    def export_csv(self, dataframe, filename):
        path = self.output_dir / filename
        try:
            dataframe.to_csv(path, index=False, encoding="utf-8")
        except (OSError, ValueError) as error:
            raise DatasetError(f"Could not export CSV: {error}") from error
        return path
