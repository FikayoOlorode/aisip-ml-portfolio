'''Student Score Analyzer'''
def analyze_scores(scores):
    """Calculates average, highest, and lowest scores."""
    if not scores:
        return 0, 0, 0
    
    avg_score = sum(scores) / len(scores)
    highest_score = max(scores)
    lowest_score = min(scores)
    
    # Returning multiple values as a tuple
    return avg_score, highest_score, lowest_score

# List of student scores in Mathematics
math_scores = [78, 85, 62, 91, 55, 88, 73, 95]

# Tuple unpacking to assign the returned values to individual variables
average, highest, lowest = analyze_scores(math_scores)

print("--- Exam Score Analysis ---")
print(f"Class Average: {average:.1f}%")
print(f"Highest Score: {highest}%")
print(f"Lowest Score:  {lowest}%")
