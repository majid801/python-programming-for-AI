class DatasetError(Exception):
    """Base exception for dataset application errors."""


class ValidationError(DatasetError):
    """Raised when user-provided dataset information is invalid."""


class DatasetNotFoundError(DatasetError):
    """Raised when a requested dataset does not exist."""
