from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_similarity(text1, text2):
    """
    Calculates cosine similarity between two texts using TF-IDF.
    
    Args:
        text1: String, text of the first document.
        text2: String, text of the second document.
        
    Returns:
        Float, similarity score between 0.0 and 1.0.
    """
    if not text1 or not text2:
        return 0.0
        
    vectorizer = TfidfVectorizer(stop_words='english')
    
    try:
        tfidf_matrix = vectorizer.fit_transform([text1, text2])
        similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
        return round(float(similarity), 4)
    except Exception as e:
        print(f"Error calculating similarity: {e}")
        return 0.0

def find_anomalies(docs_data):
    """
    Compares multiple extracted policies and flags anomalies.
    For simplicity, it flags values that differ from the majority.
    
    Args:
        docs_data: List of dictionaries (extracted features from nlp.py).
    
    Returns:
        Dictionary highlighting differences. Example structure:
        {
           "Coverage Type": { "docs_with_value1": [0, 1], "docs_with_value2": [2] },
           ...
        }
    """
    anomalies = {}
    
    if len(docs_data) < 2:
        return anomalies
        
    # Keys we want to check for exact mismatch
    keys_to_compare = ["Coverage Type", "Duration"]
    
    for key in keys_to_compare:
        value_map = {}
        for idx, data in enumerate(docs_data):
            val = data.get(key, "Not Found")
            if val not in value_map:
                value_map[val] = []
            value_map[val].append(idx)
            
        if len(value_map) > 1:
            anomalies[key] = value_map
            
    return anomalies
