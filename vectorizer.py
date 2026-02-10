# src/vectorizer.py
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def compute_similarity(text1, text2):
    """
    Compute cosine similarity between two texts using TF-IDF
    """
    vectorizer = TfidfVectorizer()
    tfidf = vectorizer.fit_transform([text1, text2])
    sim_score = cosine_similarity(tfidf[0:1], tfidf[1:2])[0][0]
    
    return sim_score
"""This part of the project is used to measure how similar a resume is to a job description using Artificial Intelligence and NLP techniques. The vectorizer file converts text data into numerical form using TF-IDF (Term Frequency–Inverse Document Frequency), which helps identify important words in the resume and job description. After converting text into numbers, the system uses cosine similarity to calculate how closely the resume matches the job description. The similarity score is returned between 0 and 1, where values closer to 1 indicate a strong match and values closer to 0 indicate a weak match. In the overall project workflow, this module is used after text preprocessing and before match score calculation. It helps the system understand meaning and context instead of just matching keywords. This makes the system more intelligent and closer to real industry recruitment tools. The output similarity score is later combined with skill matching and experience relevance to generate the final match score and rank candidate"""