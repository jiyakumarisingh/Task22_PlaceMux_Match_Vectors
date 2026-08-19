import pytest

from src.competency_mapper import (
    build_competency_record,
    threshold_to_competency,
)


def test_beginner_competency():
    assert threshold_to_competency(1) == "Beginner"
    assert threshold_to_competency(20) == "Beginner"


def test_basic_competency():
    assert threshold_to_competency(21) == "Basic"
    assert threshold_to_competency(40) == "Basic"


def test_intermediate_competency():
    assert threshold_to_competency(41) == "Intermediate"
    assert threshold_to_competency(60) == "Intermediate"


def test_advanced_competency():
    assert threshold_to_competency(61) == "Advanced"
    assert threshold_to_competency(80) == "Advanced"


def test_expert_competency():
    assert threshold_to_competency(81) == "Expert"
    assert threshold_to_competency(100) == "Expert"


def test_invalid_threshold_below_range():
    with pytest.raises(ValueError):
        threshold_to_competency(0)


def test_invalid_threshold_above_range():
    with pytest.raises(ValueError):
        threshold_to_competency(101)


def test_invalid_threshold_type():
    with pytest.raises(TypeError):
        threshold_to_competency("70")


def test_build_competency_record():

    result = build_competency_record(
        "python",
        75,
    )

    assert result["skill"] == "python"
    assert result["threshold"] == 75
    assert result["level"] == "L75"
    assert result["competency"] == "Advanced"