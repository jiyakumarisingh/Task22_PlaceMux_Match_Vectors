import pandas as pd

from src.threshold_validator import (
    validate_threshold_value,
    validate_thresholds,
)


def test_valid_threshold_values():
    assert validate_threshold_value(1) is True
    assert validate_threshold_value(50) is True
    assert validate_threshold_value(100) is True


def test_invalid_threshold_below_range():
    assert validate_threshold_value(0) is False
    assert validate_threshold_value(-1) is False


def test_invalid_threshold_above_range():
    assert validate_threshold_value(101) is False
    assert validate_threshold_value(150) is False


def test_invalid_non_numeric_threshold():
    assert validate_threshold_value("high") is False
    assert validate_threshold_value("L70") is False


def test_missing_threshold():
    assert validate_threshold_value(None) is False
    assert validate_threshold_value(float("nan")) is False


def test_valid_threshold_dataframe():

    df = pd.DataFrame(
        {
            "job_id": ["J001", "J001", "J002"],
            "skill": ["python", "sql", "python"],
            "threshold": [70, 60, 80],
        }
    )

    result = validate_thresholds(df)

    assert result["valid"] is True
    assert result["total_records"] == 3
    assert result["invalid_records"] == 0


def test_invalid_threshold_dataframe():

    df = pd.DataFrame(
        {
            "job_id": ["J001", "J001"],
            "skill": ["python", "sql"],
            "threshold": [70, 101],
        }
    )

    result = validate_thresholds(df)

    assert result["valid"] is False
    assert result["invalid_records"] > 0


def test_missing_required_columns():

    df = pd.DataFrame(
        {
            "job_id": ["J001"],
            "threshold": [70],
        }
    )

    result = validate_thresholds(df)

    assert result["valid"] is False
    assert len(result["errors"]) > 0


def test_duplicate_job_skill():

    df = pd.DataFrame(
        {
            "job_id": ["J001", "J001"],
            "skill": ["python", "python"],
            "threshold": [70, 80],
        }
    )

    result = validate_thresholds(df)

    assert result["valid"] is False
    assert any(
        "Duplicate threshold definition" in error
        for error in result["errors"]
    )