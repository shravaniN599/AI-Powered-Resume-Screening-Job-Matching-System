# app2.py
from flask import Flask, request, jsonify
import os
from src.resume_parser import extract_text
from src.text_preprocessing import preprocess_text
from src.skill_extractor import extract_skills, SKILL_LIST
from src.vectorizer import compute_similarity
from src.matcher import calculate_match_score

app = Flask(__name__)  # ⚡ Flask app initialization

# Home route to check if API is running
@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Resume Screening API is running ✅"})

# Upload a resume file and compute match score
@app.route("/upload_resume", methods=["POST"])
def upload_resume():
    """
    POST Form-Data Example (Postman):
    - Key: file (Type: File) -> choose PDF/DOCX
    - Key: job_description (Type: Text) -> paste JD text
    """
    if "file" not in request.files:
        return jsonify({"error": "No file part"}), 400

    file = request.files["file"]
    jd_text = request.form.get("job_descriptions", "")

    if not file.filename:
        return jsonify({"error": "No selected file"}), 400

    # Save the file temporarily
    temp_dir = "temp_upload"
    os.makedirs(temp_dir, exist_ok=True)
    temp_path = os.path.join(temp_dir, file.filename)
    file.save(temp_path)

    try:
        # Step 1: Parse and preprocess text
        raw_resume = extract_text(temp_path)
        clean_resume = preprocess_text(raw_resume)
        clean_jd = preprocess_text(jd_text)

        # Step 2: Extract skills
        resume_skills = extract_skills(clean_resume, SKILL_LIST)
        jd_skills = extract_skills(clean_jd, SKILL_LIST)

        # Step 3: Compute similarity
        similarity_score = compute_similarity(clean_resume, clean_jd)

        # Step 4: Calculate match score
        final_score = calculate_match_score(resume_skills, jd_skills, similarity_score)

        # Return results
        return jsonify({
            "resume_skills": resume_skills,
            "jd_skills": jd_skills,
            "similarity_score": round(similarity_score * 100, 2),
            "match_score": round(final_score, 2)
        })

    finally:
        # Clean up temporary file
        if os.path.exists(temp_path):
            os.remove(temp_path)

if __name__ == "__main__":
    # ⚡ debug=False for production, True for local testing
    app.run(host="0.0.0.0", port=5000, debug=True)
