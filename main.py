"""
PlaceMux Task 22
End-to-End Matching Demo

Loads real sample data, validates thresholds,
generates a student-job match, and displays
an explainable result.
"""

from pathlib import Path

import pandas as pd

from src.matcher import match_student_to_job
from src.threshold_validator import validate_threshold_file


DATA_DIR = Path("data")


def load_data():
    """Load students and job threshold data."""

    students = pd.read_csv(
        DATA_DIR / "students.csv"
    )

    thresholds = pd.read_csv(
        DATA_DIR / "job_thresholds.csv"
    )

    return students, thresholds


def display_result(result):
    """Display an explainable matching result."""

    print("-" * 70)

    for skill in result["skill_results"]:

        status = (
            "PASS"
            if skill["passed"]
            else "FAIL"
        )

        print(
            f"{skill['skill']:<20}"
            f"Student: {skill['student_score']:>5.0f}  "
            f"Required: {skill['threshold']:>5}  "
            f"Gap: {skill['gap']:>5.0f}  "
            f"{status}"
        )

    print("-" * 70)

    print(
        f"Match Score:        "
        f"{result['match_score_percent']:.2f}%"
    )

    print(
        f"Passed Skills:      "
        f"{result['passed_skills']}/"
        f"{result['total_skills']}"
    )

    print(
        f"Threshold Eligible: "
        f"{result['threshold_eligible']}"
    )

    print(
        f"Decision:            "
        f"{result['decision']}"
    )

    print("-" * 70)

    print("WHY:")

    for explanation in result["explanations"]:
        print(f"- {explanation}")

    print("-" * 70)

    print("SUMMARY:")
    print(result["summary"])

    print("-" * 70)

    print(
        f"Match Vector: {result['vector']}"
    )


def main():

    print("=" * 70)
    print(" " * 15 + "PLACEMUX TASK 22")
    print(" " * 8 + "MATCHING INTELLIGENCE DEMO")
    print("=" * 70)

    # --------------------------------------------------
    # 1. Validate threshold data
    # --------------------------------------------------

    print("\n[1] VALIDATING JOB THRESHOLDS")

    validation = validate_threshold_file(
        "data/job_thresholds.csv"
    )

    print(
        f"Threshold validation: "
        f"{'PASSED' if validation['valid'] else 'FAILED'}"
    )

    print(
        f"Records checked: "
        f"{validation['total_records']}"
    )

    if not validation["valid"]:

        print("\nValidation errors:")

        for error in validation["errors"]:
            print(f"- {error}")

        return

    # --------------------------------------------------
    # 2. Load real sample data
    # --------------------------------------------------

    print("\n[2] LOADING SAMPLE DATA")

    students, thresholds = load_data()

    print(
        f"Students loaded: {len(students)}"
    )

    print(
        f"Jobs loaded: "
        f"{thresholds['job_id'].nunique()}"
    )

    # --------------------------------------------------
    # 3. Select demo student and job
    # --------------------------------------------------

    student_id = "S001"
    job_id = "J001"

    print("\n[3] MATCHING")

    print(
        f"Student: {student_id}"
    )

    print(
        f"Job: {job_id}"
    )

    student_rows = students[
        students["student_id"] == student_id
    ]

    job_thresholds = thresholds[
        thresholds["job_id"] == job_id
    ]

    if student_rows.empty:

        print(
            f"Student '{student_id}' not found."
        )

        return

    if job_thresholds.empty:

        print(
            f"Job '{job_id}' not found."
        )

        return

    student = student_rows.iloc[0]

    result = match_student_to_job(
        student,
        job_thresholds,
    )

    # --------------------------------------------------
    # 4. Display explainable result
    # --------------------------------------------------

    print("\n[4] MATCH RESULT")

    print(
        f"Student ID: {result['student_id']}"
    )

    print(
        f"Job ID:     {result['job_id']}"
    )

    display_result(result)

    print("=" * 70)
    print("DEMO COMPLETE")
    print("=" * 70)


if __name__ == "__main__":
    main()