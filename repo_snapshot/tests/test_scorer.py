# Test file for the scorer module

from src.scorer import score

def test_score():
    """Test the score function with a simple example."""
    outputs = [
        {"correct": True},
        {"correct": False}
    ]
    assert score(outputs) == 0.5
