# Python Dataset Management System

A modular command-line application built with Python, NumPy and Pandas. It lets a user create, view, analyze, delete and export small datasets.

## Features

- Add datasets containing student-style records (name, age and score).
- Validate dataset names and record fields before saving.
- List, view and delete saved datasets.
- Store datasets in a JSON file so they remain available after the program closes.
- Display dataset summaries, missing-value counts, duplicate-row counts and numeric statistics.
- Export a dataset to CSV.
- Handle invalid input, missing datasets and file errors with clear messages.

## Project structure

```text
python_programming_for_ai/
├── main.py
├── modules/
│   ├── __init__.py
│   ├── analyzer.py
│   ├── dataset_manager.py
│   ├── exceptions.py
│   ├── file_handler.py
│   └── validator.py
├── data/
├── output/
├── tests/
│   ├── __init__.py
│   └── test_application.py
├── requirements.txt
└── .gitignore
```

## Requirements

- Python 3.10 or newer
- NumPy
- Pandas

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run the application

From the project folder:

```bash
python main.py
```

Choose an option from the menu. When adding a dataset, enter a name and the number of records. Each record contains a name, age and score.

The application stores data in `data/datasets.json`. CSV exports are written to the `output/` folder.

## Run tests

```bash
python -m unittest discover -s tests -v
```

The tests cover validation, adding and retrieving datasets, duplicate and missing dataset handling, deletion, JSON persistence, and analysis.

## Python concepts demonstrated

- **Collections:** dictionaries store datasets; lists store records; sets are used to validate required fields.
- **Functions:** menu actions, input helpers and validation functions.
- **OOP:** `DatasetManager`, `DatasetAnalyzer` and `FileHandler` classes.
- **Exception handling:** custom exceptions and handling for invalid input and file errors.
- **File and JSON processing:** persistent dataset storage and CSV export.
- **Modules and packages:** application functionality is separated into the `modules` package.
- **NumPy and Pandas:** DataFrame storage, summaries, descriptive statistics and standard deviation calculations.

## Notes

This project uses a small, fixed record format (name, age and score) to keep the command-line workflow easy to operate and test. It is intended as a practical Python programming exercise, not as a production database system.
