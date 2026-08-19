import pandas as pd

from src.vectorizer import (
    create_vector_dataframe,
    generate_match_vector,
)


def create_student():
    return pd.Series(
        {
            "student_id": "S001",
            "python": 85,
            "sql": 70,
            "machine_learning": 72,
        }
    )


def create_job_thresholds():
    return pd.DataFrame(
        {
            "job_id": ["J001", "J001", "J001"],
            "skill": [
                "python",
                "sql",
                "machine_learning",
            ],
            "threshold": [70, 60, 75],
        }
    )


def test_match_vector_generation():

    student = create_student()
    thresholds = create_job_thresholds()

    result = generate_match_vector(
        student,
        thresholds,
    )

    assert result["student_id"] == "S001"
    assert result["job_id"] == "J001"

    assert len(result["vector"]) == 3
    assert result["vector"][0] == 1.0
    assert result["vector"][1] == 1.0

    # 72 / 75 = 0.96
    assert result["vector"][2] == 0.96


def test_match_score():

    student = create_student()
    thresholds = create_job_thresholds()

    result = generate_match_vector(
        student,
        thresholds,
    )

    expected_score = (
        1.0 + 1.0 + 0.96
    ) / 3

    assert result["match_score"] == round(
        expected_score,
        4,
    )


def test_passed_skills_count():

    student = create_student()
    thresholds = create_job_thresholds()

    result = generate_match_vector(
        student,
        thresholds,
    )

    assert result["passed_skills"] == 2
    assert result["total_skills"] == 3


def test_threshold_eligibility():

    student = create_student()
    thresholds = create_job_thresholds()

    result = generate_match_vector(
        student,
        thresholds,
    )

    assert result["threshold_eligible"] is False


def test_missing_student_skill():

    student = pd.Series(
        {
            "student_id": "S002",
            "python": 80,
        }
    )

    thresholds = pd.DataFrame(
        {
            "job_id": ["J001"],
            "skill": ["sql"],
            "threshold": [60],
        }
    )

    result = generate_match_vector(
        student,
        thresholds,
    )

    assert result["vector"] == [0.0]
    assert result["passed_skills"] == 0
    assert result["threshold_eligible"] is False


def test_all_thresholds_pass():

    student = pd.Series(
        {
            "student_id": "S003",
            "python": 90,
            "sql": 80,
        }
    )

    thresholds = pd.DataFrame(
        {
            "job_id": ["J001", "J001"],
            "skill": ["python", "sql"],
            "threshold": [70, 60],
        }
    )

    result = generate_match_vector(
        student,
        thresholds,
    )

    assert result["passed_skills"] == 2
    assert result["total_skills"] == 2
    assert result["threshold_eligible"] is True
    assert result["vector"] == [1.0, 1.0]


def test_vector_dataframe_creation():

    student = create_student()
    thresholds = create_job_thresholds()

    result = generate_match_vector(
        student,
        thresholds,
    )

    df = create_vector_dataframe(
        [result]
    )

    assert len(df) == 1
    assert df.iloc[0]["student_id"] == "S001"
    assert df.iloc[0]["job_id"] == "J001"
    assert "match_score" in df.columns
    assert "match_vector" in df.columns