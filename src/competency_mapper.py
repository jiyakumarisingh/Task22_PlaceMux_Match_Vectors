"""
PlaceMux Task 22
Threshold to Competency Mapping
"""


def threshold_to_competency(threshold: int) -> str:
    """
    Convert an L1-L100 threshold into a competency level.

    L1-L20   -> Beginner
    L21-L40  -> Basic
    L41-L60  -> Intermediate
    L61-L80  -> Advanced
    L81-L100 -> Expert
    """

    if not isinstance(threshold, int):
        raise TypeError("Threshold must be an integer.")

    if threshold < 1 or threshold > 100:
        raise ValueError(
            "Threshold must be between L1 and L100."
        )

    if threshold <= 20:
        return "Beginner"

    if threshold <= 40:
        return "Basic"

    if threshold <= 60:
        return "Intermediate"

    if threshold <= 80:
        return "Advanced"

    return "Expert"


def build_competency_record(
    skill: str,
    threshold: int,
) -> dict:
    """
    Create a competency representation for a job skill.
    """

    return {
        "skill": skill,
        "threshold": threshold,
        "level": f"L{threshold}",
        "competency": threshold_to_competency(threshold),
    }


if __name__ == "__main__":

    test_thresholds = [10, 25, 50, 70, 90]

    print("=" * 60)
    print("PLACEMUX - COMPETENCY MAPPING")
    print("=" * 60)

    for threshold in test_thresholds:

        competency = threshold_to_competency(threshold)

        print(
            f"L{threshold:<3} -> {competency}"
        )