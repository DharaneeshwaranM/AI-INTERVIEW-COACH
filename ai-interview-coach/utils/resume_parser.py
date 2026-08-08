# -*- coding: utf-8 -*-
import re
from pypdf import PdfReader

ROLE_KEYWORDS = {
    "Software Engineer": ["algorithm", "data structure", "software", "oop", "system design", "git"],
    "Java Developer": ["java", "spring", "hibernate", "jvm", "maven", "j2ee"],
    "Python Developer": ["python", "django", "flask", "pandas", "numpy", "fastapi"],
    "AI/ML Engineer": ["machine learning", "tensorflow", "pytorch", "deep learning", "neural network",
                        "nlp", "ai", "ml", "scikit"],
    "Data Analyst": ["sql", "excel", "tableau", "power bi", "data analysis", "visualization", "statistics"],
    "Frontend Developer": ["react", "javascript", "html", "css", "vue", "angular", "frontend"],
    "Backend Developer": ["node.js", "backend", "api", "rest", "microservices", "database", "server"],
}


def extract_text_from_resume(filepath):
    text = ""
    if filepath.lower().endswith(".pdf"):
        reader = PdfReader(filepath)
        for page in reader.pages:
            page_text = page.extract_text() or ""
            text += page_text + "\n"
    else:
        with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
            text = f.read()
    return text


def suggest_role_from_resume(resume_text):
    text_lower = resume_text.lower()
    scores = {}
    for role, keywords in ROLE_KEYWORDS.items():
        score = sum(text_lower.count(kw) for kw in keywords)
        scores[role] = score

    best_role = max(scores, key=scores.get)
    if scores[best_role] == 0:
        best_role = "Software Engineer"
    return best_role, scores


def extract_skills(resume_text):
    """Extract a flat list of recognized technical skills mentioned in the resume."""
    text_lower = resume_text.lower()
    found = set()
    for keywords in ROLE_KEYWORDS.values():
        for kw in keywords:
            if kw in text_lower:
                found.add(kw)
    return sorted(found)
