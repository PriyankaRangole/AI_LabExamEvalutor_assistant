# ==========================================================
# AI LAB EVALUATION ASSISTANT
# Version 2.0


import os
import json
import zipfile
from pathlib import Path
from typing import TypedDict

from dotenv import load_dotenv

from tkinter import Tk
from tkinter.filedialog import askopenfilename

from pypdf import PdfReader

from langchain_groq import ChatGroq

from langgraph.graph import StateGraph, END

# ==========================================================
# Load Environment
# ==========================================================

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

MODEL_NAME = os.getenv("MODEL_NAME")

TEMPERATURE = float(os.getenv("TEMPERATURE"))

REPORT_FOLDER = os.getenv("REPORT_FOLDER")

EXTRACT_FOLDER = os.getenv("EXTRACT_FOLDER")

MARKING_SCHEMA_PATH = os.getenv("MARKING_SCHEMA")
question_pdf=os.getenv("question_paper_path")
if not question_pdf:
       raise ValueError("ques paper is not set in env")



QUESTION_EXTENSIONS = os.getenv(
    "QUESTION_EXTENSIONS"
).split(",")

SOURCE_EXTENSIONS = os.getenv(
    "SOURCE_EXTENSIONS"
).split(",")

ZIP_EXTENSION = os.getenv(
    "ZIP_EXTENSION"
)

# ==========================================================
# Initialize Groq
# ==========================================================

llm = ChatGroq(

    api_key=GROQ_API_KEY,

    model=MODEL_NAME,

    temperature=TEMPERATURE

)

# ==========================================================
# Load Generic Marking Schema
# ==========================================================

with open(

    MARKING_SCHEMA_PATH,

    "r",

    encoding="utf-8"

) as file:

    MARKING_SCHEMA = json.load(file)

print("\nGeneric Marking Schema Loaded.")

# ==========================================================
# LangGraph State
# ==========================================================

class EvaluationState(TypedDict):

    question_text: str

    question_analysis: dict

    faculty_source: str

    student_source: str

    student_id: str

    code_analysis: dict

    evaluation_prompt: str

    evaluation_result: dict

    markdown_report: str

# ==========================================================
# Common File Picker
# ==========================================================

def browse_file(

        title,

        filetypes

):

    root = Tk()

    root.withdraw()

    filename = askopenfilename(

        title=title,

        filetypes=filetypes

    )

    root.destroy()

    return filename

# ==========================================================
# Read Question Paper
# ==========================================================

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

# ==========================================================
# Extract ZIP
# ==========================================================

def extract_zip(zip_path):

    folder = Path(EXTRACT_FOLDER)

    folder.mkdir(

        exist_ok=True

    )

    output = folder / Path(zip_path).stem

    output.mkdir(

        exist_ok=True

    )

    with zipfile.ZipFile(

        zip_path,

        "r"

    ) as zip_ref:

        zip_ref.extractall(output)

    print(f"\nExtracted -> {output}")

    return output

# ==========================================================
# Read Source Files
# ==========================================================

def read_source_code(folder):

    source = ""

    print("\nLoading Source Files...\n")

    for file in Path(folder).rglob("*"):

        if file.is_file():

            if file.suffix.lower() in SOURCE_EXTENSIONS:

                print(file.name)

                try:

                    with open(

                        file,

                        "r",

                        encoding="utf-8",

                        errors="ignore"

                    ) as f:

                        source += f"""

==================================================
FILE : {file.name}
==================================================

{f.read()}

"""

                except:

                    pass

    return source

# ==========================================================
# Upload Question Paper
# ==========================================================

def upload_question():

    # print("\nLoading Question Paper...")

    # question_path = os.getenv("QUESTION_PAPER")

    # if not question_path:
    #     raise Exception("QUESTION_PAPER is not configured in .env")

    # if not os.path.exists(question_path):
    #     raise FileNotFoundError(
    #         f"Question paper not found: {question_path}"
    #     )

    # print(f"Question Paper: {question_path}")

    return read_question_paper(question_pdf)

# ==========================================================
# Upload Faculty Solution
# ==========================================================

def upload_faculty_zip():

    print("\nSelect Faculty Solution ZIP")

    file = browse_file(

        "Faculty ZIP",

        [

            (

                "ZIP",

                "*.zip"

            )

        ]

    )

    if not file:

        raise Exception(

            "Faculty ZIP not selected."

        )

    return file

# ==========================================================
# Upload Student Solution
# ==========================================================

def upload_student_zip():

    print("\nSelect Student Solution ZIP")

    file = browse_file(

        "Student ZIP",

        [

            (

                "ZIP",

                "*.zip"

            )

        ]

    )

    if not file:

        raise Exception(

            "Student ZIP not selected."

        )

    return file

# ==========================================================
# Student ID
# ==========================================================

def get_student_id():

    return input(

        "\nEnter Student ID : "

    ).strip()

# ==========================================================
# Parse JSON from LLM
# ==========================================================

def parse_json(response):

    response = response.replace(

        "```json",

        ""

    )

    response = response.replace(

        "```",

        ""

    )

    response = response.strip()

    return json.loads(response)

# ==========================================================
# Display Banner
# ==========================================================

def banner():

    print("=" * 70)

    print("      AI LAB EVALUATION ASSISTANT")

    print("=" * 70)

    # ==========================================================
# PART 2
# LangGraph AI Agents
# ==========================================================

# ==========================================================
# Question Analyzer Agent
# ==========================================================

def question_analyzer_agent(state: EvaluationState):

    print("\n======================================")
    print("Question Analyzer Agent")
    print("======================================")

    prompt = f"""
You are an expert university laboratory examiner.

You have two inputs:

1. Question Paper

2. Generic Marking Schema

Question Paper
=======================

{state["question_text"]}

=======================

Generic Marking Schema

{json.dumps(MARKING_SCHEMA, indent=4)}

=======================

Your task

Read the question paper carefully.

Extract ONLY information required for evaluation.

Extract

1. Exam Title

2. Programming Language

3. Required Classes

4. Required Functionalities

5. Required Validations

6. Whether Menu Driven

7. Additional Requirements

Return ONLY JSON.

Example

{{
    "exam_title":"",

    "programming_language":"",

    "required_classes":[

    ],

    "required_functionalities":[

    ],

    "required_validations":[

    ],

    "menu_driven":true,

    "additional_requirements":[

    ]
}}

Do not explain anything.

Return valid JSON only.
"""

    response = llm.invoke(prompt)

    state["question_analysis"] = parse_json(response.content)

    print("\nQuestion Paper Analysis Completed.")

    return state


# ==========================================================
# Code Analyzer Agent
# ==========================================================

def code_analyzer_agent(state: EvaluationState):

    print("\n======================================")
    print("Code Analyzer Agent")
    print("======================================")

    prompt = f"""
You are a Software Code Analyzer.

Analyze BOTH

Faculty Solution

and

Student Solution.

Faculty Solution

====================

{state["faculty_source"]}

====================

Student Solution

====================

{state["student_source"]}

====================

Your task

Extract

Faculty Classes

Faculty Functions

Student Classes

Student Functions

Student Validations

Menu Driven

Do NOT evaluate.

Return ONLY JSON.

Format

{{
    "faculty":{{

        "classes":[

        ],

        "functions":[

        ]

    }},

    "student":{{

        "classes":[

        ],

        "functions":[

        ],

        "validations":[

        ],

        "menu_driven":true

    }}

}}

Return JSON only.
"""

    response = llm.invoke(prompt)

    state["code_analysis"] = parse_json(response.content)

    print("\nCode Analysis Completed.")

    return state


# ==========================================================
# Prompt Builder Agent
# ==========================================================

def prompt_builder_agent(state: EvaluationState):

    print("\n======================================")
    print("Prompt Builder Agent")
    print("======================================")

    evaluation_prompt = f"""
You are an AI Lab Evaluation Assistant.

Use ONLY the following information.

===================================================

Question Analysis

{json.dumps(state["question_analysis"], indent=4)}

===================================================

Code Analysis

{json.dumps(state["code_analysis"], indent=4)}

===================================================

Marking Schema

{json.dumps(MARKING_SCHEMA, indent=4)}

===================================================

Evaluation Rules

1. Compare Faculty and Student implementation.

2. Accept different coding styles.

3. Ignore formatting.

4. Ignore variable names.

5. Ignore method names if functionality matches.

6. Compare functionality.

7. Award partial marks.

8. Mention missing implementation.

9. Mention matched implementation.

10. Produce structured JSON.

Return ONLY JSON.

"""

    state["evaluation_prompt"] = evaluation_prompt

    print("\nEvaluation Prompt Prepared.")

    return state

   # ==========================================================
# PART 3
# Evaluation Agent
# ==========================================================

def evaluation_agent(state: EvaluationState):

    print("\n========================================")
    print("Evaluation Agent")
    print("========================================")

    response = llm.invoke(state["evaluation_prompt"])

    state["evaluation_result"] = parse_json(response.content)

    print("\nEvaluation Completed.")

    return state


# ==========================================================
# Update Prompt Builder
# ==========================================================

def prompt_builder_agent(state: EvaluationState):

    print("\n========================================")
    print("Prompt Builder Agent")
    print("========================================")

    state["evaluation_prompt"] = f"""
You are an Expert University Laboratory Evaluator.

Your responsibility is to evaluate ONLY.

---------------------------------------------------------

Question Analysis

{json.dumps(state["question_analysis"],indent=4)}

---------------------------------------------------------

Generic Marking Scheme

{json.dumps(MARKING_SCHEMA,indent=4)}

---------------------------------------------------------

Faculty Code Analysis

{json.dumps(state["code_analysis"]["faculty"],indent=4)}

---------------------------------------------------------

Student Code Analysis

{json.dumps(state["code_analysis"]["student"],indent=4)}

---------------------------------------------------------

Evaluation Rules

1.

For every required class

check

• class created

• constructor

• attributes

• getters

• setters

• display()/toString()

Award

Full Marks

if complete.

Otherwise award implementation percentage.

---------------------------------------------------------

2.

Menu Driven

If only menu displayed

Award 2 marks.

If menu completely works

Award Full Marks.

---------------------------------------------------------

3.

Functionality

Compare every functionality with faculty solution.

Example

Faculty

Add Student

Delete Student

Search Student

Update Student

Student

Add Student ✔

Delete Student ✔

Search Student ✘

Update Student ✔

Completion = 75%

---------------------------------------------------------

4.

Validation

Check

Input Validation

Exception Handling

Null Checking

Duplicate Checking

Award marks according to implementation percentage.

---------------------------------------------------------

5.

Code Quality

Check

Meaningful naming

Indentation

Readable methods

Small functions

Object Oriented Design

---------------------------------------------------------

6.

Accept

Different variable names

Different method names

Different coding style

ONLY compare implementation.

---------------------------------------------------------

Return ONLY JSON.

Format

{{
"student_id":"{state["student_id"]}",

"criteria":[

{{
"name":"Class",

"maximum_marks":2,

"completion_percentage":100,

"matched":[

],

"missing":[

],

"remarks":""

}}

],

"overall_completion":0,

"overall_feedback":""

}}

Never calculate marks.

Only calculate completion percentage.

Never return explanation.

Return valid JSON only.
"""

    print("Evaluation Prompt Prepared.")

    return state

   # ==========================================================
# PART 4
# Marks Calculator Agent
# Report Generator Agent
# ==========================================================

# ==========================================================
# Marks Calculator Agent
# ==========================================================

def marks_calculator_agent(state: EvaluationState):

    print("\n========================================")
    print("Marks Calculator Agent")
    print("========================================")

    evaluation = state["evaluation_result"]

    schema = MARKING_SCHEMA

    total_marks = 0

    report = []

    for criteria in evaluation["criteria"]:

        name = criteria["name"]

        completion = criteria["completion_percentage"]

        maximum_marks = criteria["maximum_marks"]

        awarded = round(
            (completion / 100) * maximum_marks,
            2
        )

        total_marks += awarded

        criteria["marks_awarded"] = awarded

        report.append(criteria)

    evaluation["criteria"] = report

    evaluation["total_marks_awarded"] = round(total_marks,2)

    evaluation["total_marks"] = schema["total_marks"]

    state["evaluation_result"] = evaluation

    print("\nMarks Calculated Successfully.")

    return state


# ==========================================================
# Markdown Report Generator
# ==========================================================

def markdown_report_agent(state: EvaluationState):

    print("\n========================================")
    print("Markdown Report Generator")
    print("========================================")

    result = state["evaluation_result"]

    markdown = f"""# AI LAB EVALUATION REPORT

---

## Student Information

Student ID : **{result["student_id"]}**

Total Marks : **{result["total_marks_awarded"]} / {result["total_marks"]}**

---

## Evaluation Summary

| Criterion | Max Marks | Completion | Awarded |
|------------|-----------|------------|---------|
"""

    for item in result["criteria"]:

        markdown += f"""| {item["name"]} | {item["maximum_marks"]} | {item["completion_percentage"]}% | {item["marks_awarded"]} |
"""

    markdown += """

---

## Detailed Evaluation

"""

    for item in result["criteria"]:

        markdown += f"""
### {item["name"]}

Maximum Marks : {item["maximum_marks"]}

Awarded Marks : {item["marks_awarded"]}

Completion : {item["completion_percentage"]} %

Matched Features

"""

        for feature in item["matched"]:

            markdown += f"- {feature}\n"

        markdown += "\nMissing Features\n\n"

        for feature in item["missing"]:

            markdown += f"- {feature}\n"

        markdown += f"""

Remarks

{item["remarks"]}

---

"""

    markdown += f"""

# Overall Feedback

{result["overall_feedback"]}

"""

    state["markdown_report"] = markdown

    return state


# ==========================================================
# Save Report
# ==========================================================

def save_report(state):

    os.makedirs(

        REPORT_FOLDER,

        exist_ok=True

    )

    filename = os.path.join(

        REPORT_FOLDER,

        f"markingscheme_{state['student_id']}.md"

    )

    with open(

        filename,

        "w",

        encoding="utf-8"

    ) as file:

        file.write(

            state["markdown_report"]

        )

    print("\nReport Saved Successfully")

    print(filename)

    return state


# ==========================================================
# Console JSON Output
# ==========================================================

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

   # ==========================================================
# PART 5
# LangGraph Workflow
# Main Application
# ==========================================================

# ==========================================================
# Build LangGraph Workflow
# ==========================================================

workflow = StateGraph(EvaluationState)

workflow.add_node(
    "Question Analyzer",
    question_analyzer_agent
)

workflow.add_node(
    "Code Analyzer",
    code_analyzer_agent
)

workflow.add_node(
    "Prompt Builder",
    prompt_builder_agent
)

workflow.add_node(
    "Evaluation Agent",
    evaluation_agent
)

workflow.add_node(
    "Marks Calculator",
    marks_calculator_agent
)

workflow.add_node(
    "Markdown Generator",
    markdown_report_agent
)

workflow.set_entry_point(
    "Question Analyzer"
)

workflow.add_edge(
    "Question Analyzer",
    "Code Analyzer"
)

workflow.add_edge(
    "Code Analyzer",
    "Prompt Builder"
)

workflow.add_edge(
    "Prompt Builder",
    "Evaluation Agent"
)

workflow.add_edge(
    "Evaluation Agent",
    "Marks Calculator"
)

workflow.add_edge(
    "Marks Calculator",
    "Markdown Generator"
)

workflow.add_edge(
    "Markdown Generator",
    END
)

graph = workflow.compile()

# ==========================================================
# Main
# ==========================================================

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