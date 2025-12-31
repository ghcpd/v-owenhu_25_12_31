from src.scorer import score

outputs = [
    {"correct": True},
    {"correct": False},
    {"correct": True},
]

result = score(outputs)
print(result)
