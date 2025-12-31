from typing import List, Dict


def score(outputs: List[Dict[str, object]]) -> float:
    """
    Compute the proportion of outputs marked as correct.

    Args:
        outputs: A list of dictionaries. Each dict should have a `"correct"` key
            whose value is truthy for a correct item (e.g., `True` or `1`).

    Returns:
        A float between 0.0 and 1.0 giving the fraction of items marked correct.
        If `outputs` is empty, returns 0.0.
    """
    if not outputs:
        return 0.0

    s = 0
    for o in outputs:
        if bool(o.get("correct")):
            s += 1
    return s / len(outputs)  # safe because we checked for empty list
