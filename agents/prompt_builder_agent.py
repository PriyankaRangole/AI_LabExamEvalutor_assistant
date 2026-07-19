from graph.state import EvaluationState
from graph.state import *
from services.llm_service import *
from utils.parser import *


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

{json.dumps(MARKING_SCHEMA_PATH, indent=4)}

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

{json.dumps(MARKING_SCHEMA_PATH,indent=4)}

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