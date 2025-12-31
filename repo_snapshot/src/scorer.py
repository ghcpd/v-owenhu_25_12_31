def score(outputs):
    s = 0
    for o in outputs:
        if o.get("correct"):
            s += 1
    return s / len(outputs)
