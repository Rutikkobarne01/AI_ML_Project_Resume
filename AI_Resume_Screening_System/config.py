import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

SECRET_KEY = "AI_RESUME_SCREENING_SECRET_KEY"

UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")

DATABASE = os.path.join(BASE_DIR, "database", "resume.db")

ALLOWED_EXTENSIONS = {"pdf", "docx"}

MAX_CONTENT_LENGTH = 16 * 1024 * 1024