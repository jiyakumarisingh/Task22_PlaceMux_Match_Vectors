"""
PlaceMux Task 22
Matching Decision & Explainability

Converts match-vector results into a clear
PASS / FAIL decision with plain-English reasons.
"""

from typing import Dict, List

import pandas as pd

from src.vectorizer import generate_match_vector

def build_explanation(skill_results: List[Dict]) -> List[str]:
    """
    Build plain-English explanations for every required skill.
    """

    explanations = []

    for result in skill_results:

        skill = result["skill"]
        student_score = result["student_score"]
        threshold = result["threshold"]
        gap = result["gap"]

        if result["passed"]:

            explanations.append(
                f"{skill}: Student score {student_score:.0f} "
                f">= required threshold {threshold} - PASS."
            )

        else:

            explanations.append(
                f"{skill}: Student score {student_score:.0f} "
                f"is below required threshold {threshold} "
                f"by {abs(gap):.0f} points - FAIL."
            )

    return explanations


def match_student_to_job(
    student: pd.Series,
    job_thresholds: pd.DataFrame,
) -> Dict:
    """
    Generate a complete matching decision.
    """

    vector_result = generate_match_vector(
        student,
        job_thresholds,
    )

    explanations = build_explanation(
        vector_result["skill_results"]
    )

    if vector_result["threshold_eligible"]:

        decision = "MATCH"

        summary = (
            f"Student meets all "
            f"{vector_result['total_skills']} "
            f"required skill thresholds."
        )

    else:

        decision = "NO_MATCH"

        failed_skills = [
            result["skill"]
            for result in vector_result["skill_results"]
            if not result["passed"]
        ]

        summary = (
            "Student does not meet the required threshold "
            f"for: {', '.join(failed_skills)}."
        )

    return {
        **vector_result,
        "decision": decision,
        "explanations": explanations,
        "summary": summary,
    }


def print_match_result(result: Dict) -> None:
    """
    Print a human-readable matching result.
    """

    print("=" * 75)
    print("PLACEMUX - STUDENT JOB MATCH")
    print("=" * 75)

    print(f"Student ID: {result['student_id']}")
    print(f"Job ID:     {result['job_id']}")

    print("-" * 75)

    for skill in result["skill_results"]:

        status = (
            "PASS"
            if skill["passed"]
            else "FAIL"
        )

        print(
            f"{skill['skill']:<20}"
            f"Student: {skill['student_score']:>5.0f}   "
            f"Required: {skill['threshold']:>5}   "
            f"Gap: {skill['gap']:>5.0f}   "
            f"{status}"
        )

    print("-" * 75)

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

    print("-" * 75)

    print("WHY:")

    for explanation in result["explanations"]:
        print(f"- {explanation}")

    print()

    print("SUMMARY:")
    print(result["summary"])

    print("-" * 75)

    print(
        f"Match Vector: {result['vector']}"
    )

    print("=" * 75)


if __name__ == "__main__":

    students = pd.read_csv(
        "data/students.csv"
    )

    thresholds = pd.read_csv(
        "data/job_thresholds.csv"
    )

    # --------------------------------------------------
    # Example 1: Strong match
    # --------------------------------------------------

    student = students[
        students["student_id"] == "S001"
    ].iloc[0]

    job_thresholds = thresholds[
        thresholds["job_id"] == "J001"
    ]

    result = match_student_to_job(
        student,
        job_thresholds,
    )

    print("\nEXAMPLE 1 - STRONG MATCH\n")

    print_match_result(result)

    # --------------------------------------------------
    # Example 2: Candidate with failed thresholds
    # --------------------------------------------------

    student = students[
        students["student_id"] == "S005"
    ].iloc[0]

    job_thresholds = thresholds[
        thresholds["job_id"] == "J001"
    ]

    result = match_student_to_job(
        student,
        job_thresholds,
    )

    print("\nEXAMPLE 2 - THRESHOLD FAILURE\n")

    print_match_result(result)