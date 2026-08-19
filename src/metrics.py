"""
PlaceMux Task 22
Matching Metrics

Evaluates matching decisions using:
- Accuracy
- Precision
- Recall
- False Positive Rate

Also compares the implemented threshold matcher
against a simple overlap baseline.
"""

from pathlib import Path

import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    confusion_matrix,
)


RESULTS_PATH = Path(
    "outputs/match_results.csv"
)

METRICS_PATH = Path(
    "outputs/metrics.json"
)


def calculate_metrics(
    actual,
    predicted,
):
    """
    Calculate classification metrics.
    """

    accuracy = accuracy_score(
        actual,
        predicted,
    )

    precision = precision_score(
        actual,
        predicted,
        zero_division=0,
    )

    recall = recall_score(
        actual,
        predicted,
        zero_division=0,
    )

    tn, fp, fn, tp = confusion_matrix(
        actual,
        predicted,
        labels=[0, 1],
    ).ravel()

    false_positive_rate = (
        fp / (fp + tn)
        if (fp + tn) > 0
        else 0.0
    )

    return {
        "accuracy": round(
            accuracy,
            4,
        ),
        "precision": round(
            precision,
            4,
        ),
        "recall": round(
            recall,
            4,
        ),
        "false_positive_rate": round(
            false_positive_rate,
            4,
        ),
        "true_negative": int(tn),
        "false_positive": int(fp),
        "false_negative": int(fn),
        "true_positive": int(tp),
    }


def calculate_overlap_baseline(
    row,
):
    """
    Simple baseline:

    A match is predicted when at least 75%
    of required skills pass.

    This gives us a dumb baseline to compare
    against the strict threshold matcher.
    """

    if row["total_skills"] == 0:
        return 0

    overlap_ratio = (
        row["passed_skills"]
        / row["total_skills"]
    )

    return int(overlap_ratio >= 0.75)


def main():

    if not RESULTS_PATH.exists():

        raise FileNotFoundError(
            "match_results.csv not found. "
            "Run batch_matching.py first."
        )

    df = pd.read_csv(
        RESULTS_PATH
    )

    # --------------------------------------------------
    # Ground truth
    # --------------------------------------------------

    df["actual_match"] = (
        df["threshold_eligible"]
        .astype(int)
    )

    # --------------------------------------------------
    # Implemented matcher prediction
    # --------------------------------------------------

    df["model_prediction"] = (
        df["decision"]
        .eq("MATCH")
        .astype(int)
    )

    model_metrics = calculate_metrics(
        df["actual_match"],
        df["model_prediction"],
    )

    # --------------------------------------------------
    # Baseline prediction
    # --------------------------------------------------

    df["baseline_prediction"] = (
        df.apply(
            calculate_overlap_baseline,
            axis=1,
        )
    )

    baseline_metrics = calculate_metrics(
        df["actual_match"],
        df["baseline_prediction"],
    )

    # --------------------------------------------------
    # Save metrics
    # --------------------------------------------------

    metrics = {
        "dataset": {
            "total_matches_evaluated": len(df),
            "positive_cases": int(
                df["actual_match"].sum()
            ),
            "negative_cases": int(
                (df["actual_match"] == 0).sum()
            ),
        },
        "model": model_metrics,
        "baseline": baseline_metrics,
    }

    METRICS_PATH.write_text(
        __import__("json").dumps(
            metrics,
            indent=4,
        ),
        encoding="utf-8",
    )

    # --------------------------------------------------
    # Print results
    # --------------------------------------------------

    print("=" * 70)
    print("PLACEMUX - MATCHING METRICS")
    print("=" * 70)

    print(
        f"Evaluated combinations: {len(df)}"
    )

    print("-" * 70)

    print("IMPLEMENTED THRESHOLD MATCHER")

    print(
        f"Accuracy:           "
        f"{model_metrics['accuracy']:.4f}"
    )

    print(
        f"Precision:          "
        f"{model_metrics['precision']:.4f}"
    )

    print(
        f"Recall:             "
        f"{model_metrics['recall']:.4f}"
    )

    print(
        f"False Positive Rate:"
        f" {model_metrics['false_positive_rate']:.4f}"
    )

    print("-" * 70)

    print("BASELINE")

    print(
        f"Accuracy:           "
        f"{baseline_metrics['accuracy']:.4f}"
    )

    print(
        f"Precision:          "
        f"{baseline_metrics['precision']:.4f}"
    )

    print(
        f"Recall:             "
        f"{baseline_metrics['recall']:.4f}"
    )

    print(
        f"False Positive Rate:"
        f" {baseline_metrics['false_positive_rate']:.4f}"
    )

    print("-" * 70)

    print("CONFUSION MATRIX - MODEL")

    print(
        f"TP: {model_metrics['true_positive']}"
    )

    print(
        f"TN: {model_metrics['true_negative']}"
    )

    print(
        f"FP: {model_metrics['false_positive']}"
    )

    print(
        f"FN: {model_metrics['false_negative']}"
    )

    print("-" * 70)

    print(
        f"Saved metrics: {METRICS_PATH}"
    )

    print("=" * 70)


if __name__ == "__main__":
    main()