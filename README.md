Project Folder Structure
resume_ai_project/
│
├── app2.py
├── requirements.txt
├── README.md
│# AI-Powered Resume Screening & Job Matching System

## 📌 Project Overview
This project is an AI-based Resume Screening and Job Matching System that analyzes resumes and matches them with job descriptions using Natural Language Processing (NLP) and Machine Learning techniques.

The system goes beyond keyword matching by using semantic similarity and skill-based scoring to provide intelligent candidate ranking.

---

## 🎯 Features
- Resume text extraction (PDF, DOCX, TXT)
- NLP text preprocessing pipeline
- Skill extraction from resume and job description
- TF-IDF based semantic similarity matching
- Cosine similarity scoring
- Final match score generation (0-100)
- Resume ranking system
- Explainable AI output (matched & missing skills)
- REST API using Flask

---

## 🛠 Technologies Used
- Python
- NLP (NLTK / spaCy)
- Scikit-learn (TF-IDF, Cosine Similarity)
- Flask API
- Machine Learning Concepts

---

## 📂 Project Structure

├── src/
│   ├── resume_parser.py
│   ├── text_preprocessing.py
│   ├── skill_extractor.py
│   ├── vectorizer.py
│   ├── matcher.py
│
├── data/
│   ├── sample_resumes/
│   ├── sample_jd/
│
├── screenshots/
│
└── temp_upload/   (optional ignore later)

