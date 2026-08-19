"""
PlaceMux Task 22
Job Threshold Validation

Validates job skill thresholds against the allowed L1-L100 range.
"""

from typing import Any, Dict, List

import pandas as pd


MIN_THRESHOLD = 1
MAX_THRESHOLD = 100


def validate_threshold_value(value: Any) -> bool:
    """
    Validate a single threshold value.

    Valid range:
        L1 to L100

    Returns:
        True if valid, otherwise False.
    """

    if pd.isna(value):
        return False

    try:
        numeric_value = float(value)
    except (TypeError, ValueError):
        return False

    return (
        numeric_value.is_integer()
        and MIN_THRESHOLD <= int(numeric_value) <= MAX_THRESHOLD
    )


def validate_thresholds(
    thresholds_df: pd.DataFrame,
) -> Dict[str, Any]:
    """
    Validate the complete job threshold dataset.

    Required columns:
        job_id
        skill
        threshold

    Returns:
        Dictionary containing validation status,
        errors and summary information.
    """

    required_columns = {"job_id", "skill", "threshold"}

    missing_columns = required_columns - set(thresholds_df.columns)

    if missing_columns:
        return {
            "valid": False,
            "errors": [
                f"Missing required columns: {sorted(missing_columns)}"
            ],
            "total_records": len(thresholds_df),
            "valid_records": 0,
            "invalid_records": len(thresholds_df),
        }

    errors: List[str] = []

    for index, row in thresholds_df.iterrows():

        job_id = row["job_id"]
        skill = row["skill"]
        threshold = row["threshold"]

        # Validate job ID
        if pd.isna(job_id) or str(job_id).strip() == "":
            errors.append(
                f"Row {index}: job_id is missing."
            )

        # Validate skill
        if pd.isna(skill) or str(skill).strip() == "":
            errors.append(
                f"Row {index}: skill is missing."
            )

        # Validate threshold
        if not validate_threshold_value(threshold):
            errors.append(
                f"Row {index}: invalid threshold '{threshold}'. "
                f"Expected integer between "
                f"L{MIN_THRESHOLD} and L{MAX_THRESHOLD}."
            )

    # Detect duplicate job + skill combinations
    duplicate_mask = thresholds_df.duplicated(
        subset=["job_id", "skill"],
        keep=False,
    )

    duplicate_rows = thresholds_df[duplicate_mask]

    for _, row in duplicate_rows.iterrows():
        errors.append(
            f"Duplicate threshold definition: "
            f"job_id={row['job_id']}, skill={row['skill']}"
        )

    invalid_records = len(errors)

    return {
        "valid": invalid_records == 0,
        "errors": errors,
        "total_records": len(thresholds_df),
        "valid_records": (
            len(thresholds_df) if invalid_records == 0 else None
        ),
        "invalid_records": invalid_records,
    }


def validate_threshold_file(
    file_path: str,
) -> Dict[str, Any]:
    """
    Load and validate a threshold CSV file.
    """

    try:
        thresholds_df = pd.read_csv(file_path)
    except FileNotFoundError:
        return {
            "valid": False,
            "errors": [f"File not found: {file_path}"],
            "total_records": 0,
            "valid_records": 0,
            "invalid_records": 0,
        }
    except Exception as exc:
        return {
            "valid": False,
            "errors": [f"Unable to read file: {exc}"],
            "total_records": 0,
            "valid_records": 0,
            "invalid_records": 0,
        }

    return validate_thresholds(thresholds_df)


if __name__ == "__main__":

    result = validate_threshold_file(
        "data/job_thresholds.csv"
    )

    print("=" * 60)
    print("PLACEMUX - THRESHOLD VALIDATION")
    print("=" * 60)

    print(f"Valid: {result['valid']}")
    print(f"Total records: {result['total_records']}")
    print(f"Invalid records: {result['invalid_records']}")

    if result["errors"]:
        print("\nValidation Errors:")

        for error in result["errors"]:
            print(f"- {error}")

    else:
        print("\nAll job thresholds are valid.")
        print("Allowed range: L1 - L100")