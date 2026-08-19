"""
PlaceMux Task 22
Match Vector Generation

Builds feature vectors by comparing:
    Student verified skill scores
    against
    Job skill thresholds
"""

from typing import Dict, List

import pandas as pd


def generate_match_vector(
    student: pd.Series,
    job_thresholds: pd.DataFrame,
) -> Dict:
    """
    Generate a match vector for one student against one job.

    For every required job skill:

        ratio = student_score / threshold

    The ratio is capped at 1.0.

    Example:

        Student Python score = 85
        Job Python threshold = 70

        ratio = 85 / 70 = 1.21
        capped ratio = 1.0

    A skill passes when:

        student_score >= threshold
    """

    vector: List[float] = []
    skill_results: List[Dict] = []

    for _, requirement in job_thresholds.iterrows():

        skill = requirement["skill"]
        threshold = int(requirement["threshold"])

        # Get student's verified score.
        # If the student does not have the skill,
        # treat the score as 0.
        student_score = student.get(skill, 0)

        if pd.isna(student_score):
            student_score = 0

        student_score = float(student_score)

        # Normalized match value.
        if threshold == 0:
            ratio = 0.0
        else:
            ratio = min(student_score / threshold, 1.0)

        passed = student_score >= threshold

        gap = student_score - threshold

        vector.append(round(ratio, 4))

        skill_results.append(
            {
                "skill": skill,
                "student_score": student_score,
                "threshold": threshold,
                "match_value": round(ratio, 4),
                "passed": bool(passed),
                "gap": round(gap, 2),
            }
        )

    # Overall score is the average of skill match values.
    match_score = (
        sum(vector) / len(vector)
        if vector
        else 0.0
    )

    passed_skills = sum(
        1
        for result in skill_results
        if result["passed"]
    )

    total_skills = len(skill_results)

    # Threshold eligibility means every required skill
    # must meet its minimum threshold.
    threshold_eligible = (
        total_skills > 0
        and passed_skills == total_skills
    )

    return {
        "student_id": student["student_id"],
        "job_id": job_thresholds["job_id"].iloc[0],
        "vector": vector,
        "match_score": round(match_score, 4),
        "match_score_percent": round(match_score * 100, 2),
        "passed_skills": passed_skills,
        "total_skills": total_skills,
        "threshold_eligible": threshold_eligible,
        "skill_results": skill_results,
    }


def generate_all_match_vectors(
    students_df: pd.DataFrame,
    thresholds_df: pd.DataFrame,
) -> List[Dict]:
    """
    Generate match vectors for every student-job combination.
    """

    results = []

    for _, student in students_df.iterrows():

        for job_id, job_thresholds in thresholds_df.groupby(
            "job_id"
        ):

            result = generate_match_vector(
                student,
                job_thresholds,
            )

            results.append(result)

    return results


def create_vector_dataframe(
    match_results: List[Dict],
) -> pd.DataFrame:
    """
    Convert match results into a flat DataFrame
    suitable for persistence or downstream services.
    """

    rows = []

    for result in match_results:

        rows.append(
            {
                "student_id": result["student_id"],
                "job_id": result["job_id"],
                "match_score": result["match_score"],
                "match_score_percent": result[
                    "match_score_percent"
                ],
                "passed_skills": result["passed_skills"],
                "total_skills": result["total_skills"],
                "threshold_eligible": result[
                    "threshold_eligible"
                ],
                "match_vector": result["vector"],
            }
        )

    return pd.DataFrame(rows)


if __name__ == "__main__":

    students = pd.read_csv(
        "data/students.csv"
    )

    thresholds = pd.read_csv(
        "data/job_thresholds.csv"
    )

    # Demonstrate one real student-job match.
    student = students.iloc[0]

    job_id = "J001"

    job_thresholds = thresholds[
        thresholds["job_id"] == job_id
    ]

    result = generate_match_vector(
        student,
        job_thresholds,
    )

    print("=" * 70)
    print("PLACEMUX - MATCH VECTOR DEMO")
    print("=" * 70)

    print(
        f"Student: {result['student_id']}"
    )

    print(
        f"Job: {result['job_id']}"
    )

    print("-" * 70)

    for skill_result in result["skill_results"]:

        status = (
            "PASS"
            if skill_result["passed"]
            else "FAIL"
        )

        print(
            f"{skill_result['skill']:<20}"
            f"Student: {skill_result['student_score']:>5.0f}  "
            f"Required: {skill_result['threshold']:>5}  "
            f"{status}"
        )

    print("-" * 70)

    print(
        f"Match Score: "
        f"{result['match_score_percent']:.2f}%"
    )

    print(
        f"Passed Skills: "
        f"{result['passed_skills']}/"
        f"{result['total_skills']}"
    )

    print(
        f"Threshold Eligible: "
        f"{result['threshold_eligible']}"
    )

    print(
        f"Match Vector: "
        f"{result['vector']}"
    )

    print("=" * 70)