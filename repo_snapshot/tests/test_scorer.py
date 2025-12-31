from src.scorer import score


def test_score():
    outputs = [
        {"correct": True},
        {"correct": False}
    ]
    assert score(outputs) == 0.5


def test_empty_outputs():
    # Empty input should be handled gracefully and return 0.0
    assert score([]) == 0.0
