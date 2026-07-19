from services.llm_service import *
from utils.parser import *
from config import *
from graph.state import *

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
