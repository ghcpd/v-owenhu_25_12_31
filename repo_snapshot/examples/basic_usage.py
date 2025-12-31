from src.scorer import score


def main() -> None:
    """Simple example showing how to call `score` and what to expect."""
    outputs = [
        {"correct": True},
        {"correct": False},
        {"correct": True},
    ]

    result = score(outputs)
    # Friendly output for new contributors reading the example
    print(f"score = {result:.2f}  # expected 0.67")


if __name__ == "__main__":
    main()
