from typing import TypedDict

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
