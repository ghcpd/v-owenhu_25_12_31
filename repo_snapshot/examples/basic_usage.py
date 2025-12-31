# Basic usage example for the Model Scoring Tool

# Import the score function from the src module
from src.scorer import score

# Sample outputs: a list of dictionaries with "correct" boolean values
outputs = [
    {"correct": True},   # This output is correct
    {"correct": False},  # This output is incorrect
    {"correct": True},   # This output is correct
]

# Calculate the accuracy score
result = score(outputs)

# Print the result (should be 2/3 ≈ 0.666...)
print(result)
