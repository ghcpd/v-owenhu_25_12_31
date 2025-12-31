def score(outputs):
    """
    Calculate accuracy score from a list of model outputs.
    
    Args:
        outputs (list): List of dictionaries, each with a 'correct' boolean key.
                       Example: [{"correct": True}, {"correct": False}]
    
    Returns:
        float: Accuracy as a decimal between 0.0 and 1.0.
               Example: 0.5 means 50% accuracy
    
    Raises:
        ZeroDivisionError: If outputs list is empty
        KeyError: If a dictionary is missing the 'correct' key
    """
    correct_count = 0
    for output in outputs:
        # Check if this prediction was correct
        if output.get("correct"):
            correct_count += 1
    
    # Calculate accuracy as (correct predictions / total predictions)
    return correct_count / len(outputs)
