# Model Scoring Tool

This project provides a simple scoring utility for evaluating model outputs. It includes a tiny library, a short example, and a small command-line interface (CLI).

## Requirements

To install the development/test requirements (optional):

```bash
pip install -r requirements.txt
```

## Usage

There are a few simple ways to run the scorer:

- Example script (no arguments):

```bash
python examples/basic_usage.py
```

- Command-line (provide a JSON file with inputs):

```bash
python run.py --input data.json
```

The input JSON should be a list of objects like:

```json
[{"correct": true}, {"correct": false}]
```

## Running tests

Run the test suite with:

```bash
pytest
```

## Notes

- The scorer treats any truthy value in the `"correct"` key as correct.
- Passing an empty list returns `0.0` (no items were correct).
