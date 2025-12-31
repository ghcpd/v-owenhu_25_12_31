"""
Model Scoring Tool

A simple utility for calculating accuracy scores from model outputs.

Example:
    >>> from src.scorer import score
    >>> outputs = [{"correct": True}, {"correct": False}, {"correct": True}]
    >>> accuracy = score(outputs)
    >>> print(f"Accuracy: {accuracy}")  # Outputs: Accuracy: 0.6666...
"""

from src.scorer import score

__all__ = ['score']