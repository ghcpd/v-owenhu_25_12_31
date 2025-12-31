# Model Scoring Tool

This project provides a simple scoring utility for evaluating model outputs. It calculates accuracy by counting correct predictions.

## Quick Start

First-time contributor? Start here:

1. **Clone the repository**: `git clone <repository-url>`
2. **Install dependencies**: `pip install -r requirements.txt`
3. **Run an example**: `python examples/basic_usage.py`
4. **Run tests**: `python -m pytest tests/`

## Installation

```bash
pip install -r requirements.txt
```

## Usage

Import the scorer in your Python code:

```python
from src.scorer import score

outputs = [{"correct": True}, {"correct": False}]
accuracy = score(outputs)
print(f"Accuracy: {accuracy}")  # Output: 0.5
```

For a complete example, see `examples/basic_usage.py`.

## Input Format

The scorer expects a list of dictionaries, where each dictionary has a `"correct"` boolean key:

```python
outputs = [
    {"correct": True},   # Correct prediction
    {"correct": False},  # Incorrect prediction
]
```

## Notes

- Make sure your input data is correctly formatted (list of dictionaries with "correct" boolean key)
- See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on how to contribute
