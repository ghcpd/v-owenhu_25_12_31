"""Simple example showing how to use `src.scorer.score`.

Run with: `python examples/basic_usage.py`
"""

from src.scorer import score

# A small list of outputs; each dict uses 'correct' to mark correctness.
outputs = [
    {"correct": True},
    {"correct": False},
    {"correct": True},
]

result = score(outputs)
print(f"Score (fraction correct): {result}")
