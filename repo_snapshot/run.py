import argparse
import json
from src.scorer import score


def main():
    parser = argparse.ArgumentParser(description="Compute score for model outputs")
    parser.add_argument("--input", "-i", required=True, help="Path to JSON file containing a list of outputs")
    args = parser.parse_args()
    with open(args.input, "r", encoding="utf-8") as f:
        data = json.load(f)
    result = score(data)
    print(result)


if __name__ == "__main__":
    main()
