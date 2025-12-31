# Model Scoring Tool

A tiny, beginner-friendly utility to score model outputs (proportion correct).

## Installation (quick)

- Install the test/runtime requirement:

```bash
pip install -r requirements.txt
```

- Or install the package for development:

```bash
pip install -e .
```

## Quick example

Run the included example script:

```bash
python examples/basic_usage.py
```

## Running tests

Run the unit tests with:

```bash
pytest -q
```

## Input format

The scorer expects a sequence of objects (e.g. dicts) with a boolean-like `correct` field:

```py
[{"correct": True}, {"correct": False}, ...]
```

The function returns a float between 0.0 and 1.0 (fraction of items marked `correct`).

If you have questions or want to contribute, see `CONTRIBUTING.md` for next steps.
