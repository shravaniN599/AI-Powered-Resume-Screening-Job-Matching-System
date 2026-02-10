# src/matcher.py

def calculate_match_score(resume_skills, jd_skills, similarity_score):
    """
    Calculate final match score (0-100) combining skill match and text similarity
    """
    skill_match = len(set(resume_skills) & set(jd_skills)) / max(len(jd_skills), 1)
    total_score = (0.6 * similarity_score) + (0.4 * skill_match)
    return round(total_score * 100, 2)
