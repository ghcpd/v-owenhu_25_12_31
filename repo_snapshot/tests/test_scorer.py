from src.scorer import score
import pytest


def test_score():
    outputs = [
        {"correct": True},
        {"correct": False}
    ]
    assert score(outputs) == 0.5


def test_empty_outputs_raises():
    with pytest.raises(ValueError):
        score([])
