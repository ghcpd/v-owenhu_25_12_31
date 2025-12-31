def score(outputs: list) -> float:
    """Compute the fraction of items marked `correct`.

    Args:
        outputs: sequence of dict-like objects with a `correct` key.

    Returns:
        A float between 0.0 and 1.0 representing the proportion correct.

    Raises:
        ValueError: if `outputs` is empty.
    """
    if not outputs:
        raise ValueError("`outputs` must be a non-empty sequence")

    num_correct = sum(1 for o in outputs if bool(o.get("correct")))
    return num_correct / len(outputs)
