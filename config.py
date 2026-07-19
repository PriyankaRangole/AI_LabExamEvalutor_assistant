import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
import json

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME")
TEMPERATURE = float(os.getenv("TEMPERATURE"))

REPORT_FOLDER = os.getenv("REPORT_FOLDER")
EXTRACT_FOLDER = os.getenv("EXTRACT_FOLDER")

MARKING_SCHEMA_PATH = os.getenv("MARKING_SCHEMA")
with open(

    MARKING_SCHEMA_PATH,

    "r",

    encoding="utf-8"

) as file:

    MARKING_SCHEMA = json.load(file)

print("\nGeneric Marking Schema Loaded.")
QUESTION_PDF = os.getenv("question_paper_path")


QUESTION_EXTENSIONS = os.getenv(
    "QUESTION_EXTENSIONS"
).split(",")

SOURCE_EXTENSIONS = os.getenv(
    "SOURCE_EXTENSIONS"
).split(",")

ZIP_EXTENSION = os.getenv(
    "ZIP_EXTENSION"
)



