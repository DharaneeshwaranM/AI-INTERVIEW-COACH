import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class Config:
    SECRET_KEY = "ai-interview-coach-secret-key-change-in-production-2026"
    DATABASE_PATH = os.path.join(BASE_DIR, "data", "interview_coach.db")
    UPLOAD_FOLDER = os.path.join(BASE_DIR, "static", "uploads")
    ALLOWED_RESUME_EXTENSIONS = {"pdf", "txt"}
    ALLOWED_IMAGE_EXTENSIONS = {"png", "jpg", "jpeg", "gif"}
    MAX_CONTENT_LENGTH = 8 * 1024 * 1024  # 8 MB
    QUESTIONS_PER_INTERVIEW = 10
    SECONDS_PER_QUESTION = 120

    JOB_ROLES = [
        "Software Engineer",
        "Java Developer",
        "Python Developer",
        "AI/ML Engineer",
        "Data Analyst",
        "Frontend Developer",
        "Backend Developer",
    ]

    DIFFICULTIES = ["Easy", "Medium", "Hard"]

    COMPANIES = ["Google", "Microsoft", "Amazon", "Infosys", "TCS", "Wipro", "Accenture"]

    PERFORMANCE_LEVELS = [
        (85, "Excellent"),
        (70, "Good"),
        (50, "Average"),
        (0, "Needs Improvement"),
    ]

    @staticmethod
    def performance_level(score):
        for threshold, label in Config.PERFORMANCE_LEVELS:
            if score >= threshold:
                return label
        return "Needs Improvement"
