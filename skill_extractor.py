# src/skill_extractor.py

def extract_skills(text, skill_list):
    """
    Extract skills from text based on a predefined list
    """
    skills_found = []
    text_words = text.lower().split()
    for skill in skill_list:
        if skill.lower() in text_words:
            skills_found.append(skill)
    return skills_found

# Example skill list
SKILL_LIST = ["python", "sql", "machine learning", "nlp", "tensorflow", "pandas", "flask"]
