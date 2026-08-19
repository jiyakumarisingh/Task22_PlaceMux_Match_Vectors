"""
PlaceMux Task 22
Batch Matching

Generates match results for every student-job combination
and saves the results for downstream matching services.
"""

import json
from pathlib import Path

import pandas as pd

from src.matcher import match_student_to_job


DATA_DIR = Path("data")
OUTPUT_DIR = Path("outputs")


def run_batch_matching():

    students = pd.read_csv(
        DATA_DIR / "students.csv"
    )

    thresholds = pd.read_csv(
        DATA_DIR / "job_thresholds.csv"
    )

    results = []

    total_combinations = (
        len(students)
        * thresholds["job_id"].nunique()
    )

    print("=" * 70)
    print("PLACEMUX - BATCH MATCHING")
    print("=" * 70)

    print(f"Students: {len(students)}")
    print(
        f"Jobs: {thresholds['job_id'].nunique()}"
    )
    print(
        f"Expected combinations: {total_combinations}"
    )

    print("-" * 70)

    for _, student in students.iterrows():

        for job_id, job_thresholds in thresholds.groupby(
            "job_id"
        ):

            result = match_student_to_job(
                student,
                job_thresholds,
            )

            results.append(
                {
                    "student_id": result["student_id"],
                    "job_id": result["job_id"],
                    "match_score": result["match_score"],
                    "match_score_percent": result[
                        "match_score_percent"
                    ],
                    "passed_skills": result[
                        "passed_skills"
                    ],
                    "total_skills": result[
                        "total_skills"
                    ],
                    "threshold_eligible": result[
                        "threshold_eligible"
                    ],
                    "decision": result["decision"],
                    "match_vector": json.dumps(
                        result["vector"]
                    ),
                    "summary": result["summary"],
                }
            )

    results_df = pd.DataFrame(results)

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    output_path = (
        OUTPUT_DIR / "match_results.csv"
    )

    results_df.to_csv(
        output_path,
        index=False,
    )

    eligible_count = int(
        results_df["threshold_eligible"].sum()
    )

    no_match_count = int(
        (results_df["decision"] == "NO_MATCH").sum()
    )

    average_score = round(
        results_df["match_score_percent"].mean(),
        2,
    )

    summary = {
        "students": len(students),
        "jobs": int(
            thresholds["job_id"].nunique()
        ),
        "total_combinations": len(results_df),
        "threshold_eligible_matches": eligible_count,
        "no_matches": no_match_count,
        "average_match_score_percent": average_score,
    }

    summary_path = (
        OUTPUT_DIR / "batch_summary.json"
    )

    with open(
        summary_path,
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            summary,
            file,
            indent=4,
        )

    print(
        f"Generated results: {len(results_df)}"
    )

    print(
        f"Threshold eligible: {eligible_count}"
    )

    print(
        f"No match: {no_match_count}"
    )

    print(
        f"Average match score: {average_score}%"
    )

    print("-" * 70)

    print(
        f"Saved: {output_path}"
    )

    print(
        f"Saved: {summary_path}"
    )

    print("=" * 70)


if __name__ == "__main__":
    run_batch_matching()