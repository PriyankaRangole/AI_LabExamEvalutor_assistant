from graph.state import *
from services.llm_service import *
from utils.parser import *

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

    response = invoke(prompt)

    state["code_analysis"] = parse_json(response.content)

    print("\nCode Analysis Completed.")

    return state
