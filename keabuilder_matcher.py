import math
from collections import Counter

def text_to_vector(text):
    """Converts a string into a dictionary of word counts (vector)."""
    words = text.lower().replace(".", "").replace(",", "").split()
    return Counter(words)

def cosine_similarity(vec1, vec2):
    """Calculates the cosine similarity between two word frequency vectors."""
    intersection = set(vec1.keys()) & set(vec2.keys())
    numerator = sum([vec1[x] * vec2[x] for x in intersection])

    sum1 = sum([vec1[x]**2 for x in vec1.keys()])
    sum2 = sum([vec2[x]**2 for x in vec2.keys()])
    denominator = math.sqrt(sum1) * math.sqrt(sum2)

    if not denominator:
        return 0.0
    return float(numerator) / denominator

def find_top_match(query, samples):
    """Finds the most similar input from samples to the given query."""
    query_vector = text_to_vector(query)
    
    best_match = None
    best_score = -1.0
    
    for sample in samples:
        sample_vector = text_to_vector(sample)
        score = cosine_similarity(query_vector, sample_vector)
        
        if score > best_score:
            best_score = score
            best_match = sample
            
    return best_match, best_score

if __name__ == "__main__":
    # 3-5 Sample Inputs
    sample_inputs = [
        "Software engineer with 5 years of Python and Django experience.",
        "Marketing manager specialized in SEO, content creation, and B2B.",
        "Frontend developer experienced in React, TypeScript, and Tailwind CSS.",
        "Data scientist skilled in machine learning, Python, and data analysis."
    ]
    
    # Query to match
    test_query = "Looking for a Python developer with machine learning experience."
    
    print(f"Query: '{test_query}'\n")
    print("Samples available:")
    for i, s in enumerate(sample_inputs):
        print(f" {i+1}. {s}")
        
    match, score = find_top_match(test_query, sample_inputs)
    
    print("\n--- Result ---")
    print(f"Top Match: '{match}'")
    print(f"Similarity Score: {score:.4f}")
