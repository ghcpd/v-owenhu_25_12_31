from typing import Iterable, Mapping


def score(outputs: Iterable[Mapping]) -> float:
    """Compute the fraction of items with truthy `"correct"`.

    - Returns a float in [0.0, 1.0].
    - Safe for empty input: returns 0.0 instead of raising ZeroDivisionError.
    - Expects an iterable of mapping-like objects (dictionaries are fine).

    This function is intentionally small and easy to read for beginners.
    """
    s = 0
    count = 0
    for o in outputs:
        # tolerate non-dict but mapping-like objects; use .get when available
        try:
            if o.get("correct"):
                s += 1
        except AttributeError:
            raise TypeError("Each item passed to score must be a mapping with a 'correct' key")
        count += 1

    return (s / count) if count else 0.0
