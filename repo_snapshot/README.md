# Model Scoring Tool

This project provides a simple scoring utility for evaluating model outputs.

## Installation

Quickstart (recommended for beginners):

```bash
# create and activate a virtual environment (Windows)
python -m venv .venv
.\.venv\Scripts\activate
# install test/runtime deps (this project has no packaging)
pip install --upgrade pytest
```

## Usage

Run the small example included in the repository:

```bash
python examples/basic_usage.py
```

Or import the function in your code:

```python
from src.scorer import score
print(score([{"correct": True}, {"correct": False}]))  # -> 0.5
```

## Running tests

```bash
# from the repository root
pytest -q
```

## Notes

- `score` returns a float between 0.0 and 1.0 representing the fraction of items marked `"correct"`.
- Passing an empty list returns `0.0` (safe for beginners).
