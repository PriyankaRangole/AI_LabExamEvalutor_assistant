
from config import *
from pypdf import PdfReader
from pathlib import Path


def read_question_paper(file_path):

    extension = Path(file_path).suffix.lower()

    if extension not in QUESTION_EXTENSIONS:

        raise Exception(

            "Unsupported Question Paper."

        )

    if extension == ".pdf":

        reader = PdfReader(file_path)

        text = ""

        for page in reader.pages:

            content = page.extract_text()

            if content:

                text += content + "\n"

        return text

    else:

        with open(

            file_path,

            "r",

            encoding="utf-8",

            errors="ignore"

        ) as file:

            return file.read()