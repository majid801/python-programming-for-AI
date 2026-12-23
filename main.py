from modules.dataset_manager import DatasetManager
from modules.analyzer import DatasetAnalyzer
from modules.file_handler import FileHandler
from modules.validator import validate_dataset_name, validate_records
from modules.exceptions import DatasetError, DatasetNotFoundError, ValidationError


DATA_FILE = "datasets.json"


def show_menu():
    print("\n" + "=" * 48)
    print("       PYTHON DATASET MANAGEMENT SYSTEM")
    print("=" * 48)
    print("1. Add a dataset")
    print("2. List datasets")
    print("3. View a dataset")
    print("4. Analyze a dataset")
    print("5. Delete a dataset")
    print("6. Export a dataset to CSV")
    print("0. Save and exit")


def read_integer(prompt, minimum=1):
    while True:
        value = input(prompt).strip()
        try:
            number = int(value)
            if number < minimum:
                print(f"Enter a number greater than or equal to {minimum}.")
                continue
            return number
        except ValueError:
            print("Please enter a valid whole number.")


def collect_records():
    row_count = read_integer("How many records do you want to enter? ")
    records = []
    for row_number in range(1, row_count + 1):
        print(f"\nRecord {row_number}")
        name = input("Name: ").strip()
        age = read_integer("Age: ", minimum=0)
        score = read_number("Score: ", minimum=0)
        records.append({"name": name, "age": age, "score": score})
    return records


def read_number(prompt, minimum=None):
    while True:
        try:
            number = float(input(prompt).strip())
            if minimum is not None and number < minimum:
                print(f"Enter a number greater than or equal to {minimum}.")
                continue
            return number
        except ValueError:
            print("Please enter a valid number.")


def add_dataset(manager):
    name = input("Dataset name: ").strip()
    validate_dataset_name(name)
    records = collect_records()
    validate_records(records)
    manager.add_dataset(name, records)
    print(f"Dataset '{name}' added and saved.")


def list_datasets(manager):
    names = manager.list_datasets()
    if not names:
        print("No datasets have been saved yet.")
        return
    print("\nSaved datasets:")
    for number, name in enumerate(names, start=1):
        frame = manager.get_dataset(name)
        print(f"{number}. {name} ({len(frame)} records, {len(frame.columns)} columns)")


def choose_dataset(manager):
    name = input("Enter dataset name: ").strip()
    return name


def view_dataset(manager):
    name = choose_dataset(manager)
    frame = manager.get_dataset(name)
    print(frame.to_string(index=False))


def analyze_dataset(manager, analyzer):
    name = choose_dataset(manager)
    frame = manager.get_dataset(name)
    print("\nSummary:")
    print(analyzer.summary(frame).to_string())
    print("\nNumeric column statistics:")
    stats = analyzer.numeric_statistics(frame)
    if stats.empty:
        print("No numeric columns are available.")
    else:
        print(stats.to_string())


def delete_dataset(manager):
    name = choose_dataset(manager)
    manager.delete_dataset(name)
    print(f"Dataset '{name}' deleted.")


def export_dataset(manager, file_handler):
    name = choose_dataset(manager)
    frame = manager.get_dataset(name)
    safe_name = "".join(char if char.isalnum() or char in "-_" else "_" for char in name)
    path = file_handler.export_csv(frame, f"{safe_name}.csv")
    print(f"CSV exported to: {path}")


def main():
    file_handler = FileHandler()
    manager = DatasetManager(file_handler, DATA_FILE)
    analyzer = DatasetAnalyzer()

    try:
        manager.load()
    except DatasetError as error:
        print(f"Could not load saved datasets: {error}")
        print("The application will continue with an empty dataset collection.")

    actions = {
        "1": lambda: add_dataset(manager),
        "2": lambda: list_datasets(manager),
        "3": lambda: view_dataset(manager),
        "4": lambda: analyze_dataset(manager, analyzer),
        "5": lambda: delete_dataset(manager),
        "6": lambda: export_dataset(manager, file_handler),
    }

    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "0":
            try:
                manager.save()
                print("Your data has been saved. Goodbye!")
            except DatasetError as error:
                print(f"Could not save data: {error}")
            break

        action = actions.get(choice)
        if action is None:
            print("Invalid option. Choose a number from the menu.")
            continue

        try:
            action()
        except (ValidationError, DatasetNotFoundError, DatasetError) as error:
            print(f"Error: {error}")
        except (OSError, ValueError, TypeError) as error:
            print(f"Unable to complete that operation: {error}")


if __name__ == "__main__":
    main()
