"""
Basic usage example of the Model Scoring Tool

This example demonstrates how to:
1. Import the scorer function
2. Prepare prediction data
3. Calculate accuracy
"""

from src.scorer import score

# Example: Model predictions with correctness labels
outputs = [
    {"correct": True},    # Prediction 1 was correct
    {"correct": False},   # Prediction 2 was incorrect
    {"correct": True},    # Prediction 3 was correct
]

# Calculate accuracy score
accuracy = score(outputs)

# Display result
print(f"Number of predictions: {len(outputs)}")
print(f"Correct predictions: {sum(1 for o in outputs if o.get('correct'))}")
print(f"Accuracy: {accuracy:.2%}")  # Format as percentage (e.g., 66.67%)
