# src/ranking.py

def rank_resumes(resume_scores):
    """
    Rank resumes based on score
    resume_scores: list of tuples [(resume_name, score), ...]
    """
    ranked = sorted(resume_scores, key=lambda x: x[1], reverse=True)
    return ranked
