from modules.exceptions import ValidationError


def validate_dataset_name(name):
    if not isinstance(name, str) or not name.strip():
        raise ValidationError("Dataset name must not be empty.")
    if len(name.strip()) > 60:
        raise ValidationError("Dataset name must be 60 characters or fewer.")
    return name.strip()


def validate_records(records):
    if not isinstance(records, list) or not records:
        raise ValidationError("A dataset must contain at least one record.")

    required_fields = {"name", "age", "score"}
    for position, record in enumerate(records, start=1):
        if not isinstance(record, dict):
            raise ValidationError(f"Record {position} must be a dictionary.")
        missing = required_fields - set(record.keys())
        if missing:
            raise ValidationError(
                f"Record {position} is missing fields: {', '.join(sorted(missing))}."
            )
        if not str(record["name"]).strip():
            raise ValidationError(f"Record {position} has an empty name.")
        try:
            age = int(record["age"])
            score = float(record["score"])
        except (TypeError, ValueError):
            raise ValidationError(f"Record {position} has an invalid age or score.")
        if age < 0:
            raise ValidationError(f"Record {position} age cannot be negative.")
        if score < 0:
            raise ValidationError(f"Record {position} score cannot be negative.")
    return True
