import os

from dotenv import load_dotenv
from tkinter import Tk
from tkinter.filedialog import askopenfilename
from langchain_groq import ChatGroq
from config import *
from services.pdf_service import *
from services.report_service import *
from services.llm_service import *
from services.source_reader import *
from services.zip_service import *
from utils.banner import *
from utils.file_picker import *
from utils.parser import *

from graph.state import *
from graph.workflow import *

import json


env=load_dotenv()


def upload_question():

    # print("\nLoading Question Paper...")
    question_pdf = os.getenv("question_paper_path")
    return read_question_paper(question_pdf)

def get_student_id():

    return input(

        "\nEnter Student ID : "

    ).strip()

def print_json(state):

    print("\n========================================")

    print("FINAL JSON OUTPUT")

    print("========================================")

    print(

        json.dumps(

            state["evaluation_result"],

            indent=4

        )

    )

    return state

def main():

    banner()

    print("\nStep 1 : Upload Question Paper")

    question_text = upload_question()

    print("\nQuestion Paper Loaded Successfully.")

    print("\nStep 2 : Upload Faculty Solution")

    faculty_zip = upload_faculty_zip()

    faculty_folder = extract_zip(
        faculty_zip
    )

    faculty_source = read_source_code(
        faculty_folder
    )

    print("\nFaculty Solution Loaded.")

    print("\nStep 3 : Upload Student Solution")

    student_zip = upload_student_zip()

    student_folder = extract_zip(
        student_zip
    )

    student_source = read_source_code(
        student_folder
    )

    print("\nStudent Solution Loaded.")

    student_id = get_student_id()

    state = EvaluationState(

        question_text=question_text,

        question_analysis={},

        faculty_source=faculty_source,

        student_source=student_source,

        student_id=student_id,

        code_analysis={},

        evaluation_prompt="",

        evaluation_result={},

        markdown_report=""

    )

    print("\nStarting LangGraph Workflow...\n")

    final_state = graph.invoke(state)

    print_json(final_state)

    save_report(final_state)

    print("\n==============================================")

    print("Evaluation Completed Successfully")

    print("==============================================")

    print(
        f"\nReport Generated : "
        f"{REPORT_FOLDER}/markingscheme_{student_id}.md"
    )


# ==========================================================
# Entry Point
# ==========================================================

if __name__ == "__main__":

    main()