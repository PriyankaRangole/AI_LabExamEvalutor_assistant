import os
from dotenv import load_dotenv
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME")
TEMPERATURE = float(os.getenv("TEMPERATURE"))

REPORT_FOLDER = os.getenv("REPORT_FOLDER")
EXTRACT_FOLDER = os.getenv("EXTRACT_FOLDER")

MARKING_SCHEMA_PATH = os.getenv("MARKING_SCHEMA")
QUESTION_PDF = os.getenv("question_paper_path")