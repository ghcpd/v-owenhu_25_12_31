"""
Unit tests for the Model Scoring Tool

Tests verify that the score function correctly calculates accuracy.
"""

from src.scorer import score

def test_score():
    """
    Test that score function correctly calculates accuracy.
    
    Expected behavior:
    - 1 correct out of 2 predictions = 0.5 accuracy (50%)
    """
    outputs = [
        {"correct": True},   # 1 correct
        {"correct": False}   # 1 incorrect
    ]
    assert score(outputs) == 0.5, "Expected accuracy of 0.5 (50%)"

def test_score_all_correct():
    """
    Test that score returns 1.0 when all predictions are correct.
    """
    outputs = [
        {"correct": True},
        {"correct": True},
        {"correct": True},
    ]
    assert score(outputs) == 1.0, "Expected accuracy of 1.0 (100%)"

def test_score_all_incorrect():
    """
    Test that score returns 0.0 when all predictions are incorrect.
    """
    outputs = [
        {"correct": False},
        {"correct": False},
    ]
    assert score(outputs) == 0.0, "Expected accuracy of 0.0 (0%)"
