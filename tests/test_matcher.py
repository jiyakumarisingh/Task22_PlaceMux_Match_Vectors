import pandas as pd

from src.matcher import (
    build_explanation,
    match_student_to_job,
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


def create_thresholds():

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


def test_successful_match():

    student = pd.Series(
        {
            "student_id": "S001",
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

    result = match_student_to_job(
        student,
        thresholds,
    )

    assert result["decision"] == "MATCH"
    assert result["threshold_eligible"] is True
    assert result["passed_skills"] == 2
    assert "meets all" in result["summary"]


def test_failed_match():

    student = create_student()
    thresholds = create_thresholds()

    result = match_student_to_job(
        student,
        thresholds,
    )

    assert result["decision"] == "NO_MATCH"
    assert result["threshold_eligible"] is False
    assert result["passed_skills"] == 2
    assert result["total_skills"] == 3


def test_failed_skill_is_explained():

    student = create_student()
    thresholds = create_thresholds()

    result = match_student_to_job(
        student,
        thresholds,
    )

    explanations = result["explanations"]

    assert len(explanations) == 3

    assert any(
        "machine_learning" in explanation
        and "FAIL" in explanation
        for explanation in explanations
    )


def test_passed_skill_is_explained():

    student = create_student()
    thresholds = create_thresholds()

    result = match_student_to_job(
        student,
        thresholds,
    )

    explanations = result["explanations"]

    assert any(
        "python" in explanation
        and "PASS" in explanation
        for explanation in explanations
    )


def test_explanation_builder():

    skill_results = [
        {
            "skill": "python",
            "student_score": 85,
            "threshold": 70,
            "passed": True,
            "gap": 15,
        },
        {
            "skill": "machine_learning",
            "student_score": 72,
            "threshold": 75,
            "passed": False,
            "gap": -3,
        },
    ]

    explanations = build_explanation(
        skill_results
    )

    assert len(explanations) == 2

    assert "python" in explanations[0]
    assert "PASS" in explanations[0]

    assert "machine_learning" in explanations[1]
    assert "FAIL" in explanations[1]
    assert "3 points" in explanations[1]


def test_match_vector_is_present():

    student = create_student()
    thresholds = create_thresholds()

    result = match_student_to_job(
        student,
        thresholds,
    )

    assert "vector" in result
    assert len(result["vector"]) == 3


def test_match_score_is_present():

    student = create_student()
    thresholds = create_thresholds()

    result = match_student_to_job(
        student,
        thresholds,
    )

    assert "match_score" in result
    assert "match_score_percent" in result

    assert (
        0 <= result["match_score"] <= 1
    )


def test_summary_for_no_match():

    student = create_student()
    thresholds = create_thresholds()

    result = match_student_to_job(
        student,
        thresholds,
    )

    assert result["decision"] == "NO_MATCH"

    assert (
        "machine_learning"
        in result["summary"]
    )