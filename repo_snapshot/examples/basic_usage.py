"""Example: how to use `score` from this repository.

Run this file with: python examples/basic_usage.py
"""
from src.scorer import score

# Example predictions/outputs: each item should be a mapping with a boolean
# 'correct' key. The scorer returns the fraction (float) that are correct.
outputs = [
    {"correct": True},
    {"correct": False},
    {"correct": True},
]

def main() -> None:
    result = score(outputs)
    # friendly, explanatory output for beginners
    print(f"Score: {result:.2f}  (3 items, 2 correct -> 0.67)")


if __name__ == "__main__":
    main()
