from src.scorer import score

def test_score():
    outputs = [
        {"correct": True},
        {"correct": False}
    ]
    assert score(outputs) == 0.5
