def score(outputs):
    """
    Calculate the accuracy score from a list of model outputs.

    Args:
        outputs (list of dict): A list of dictionaries, each containing at least a "correct" key with a boolean value.

    Returns:
        float: The proportion of outputs that are correct (accuracy).

    Example:
        >>> outputs = [{"correct": True}, {"correct": False}]
        >>> score(outputs)
        0.5
    """
    s = 0
    for o in outputs:
        if o.get("correct"):
            s += 1
    return s / len(outputs)
