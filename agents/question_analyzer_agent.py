from graph.state import *
from config import *
from graph.state import *
from services.llm_service import *
from utils.parser import *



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