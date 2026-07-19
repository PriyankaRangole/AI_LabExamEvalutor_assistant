from graph.state import *
from services.llm_service import *
from utils.parser import *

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
