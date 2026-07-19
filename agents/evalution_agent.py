from graph.state import *
from services.llm_service import *
from utils.parser import *

def evaluation_agent(state: EvaluationState):

    print("\n========================================")
    print("Evaluation Agent")
    print("========================================")

    response = invoke(state["evaluation_prompt"])

    state["evaluation_result"] = parse_json(response.content)

    print("\nEvaluation Completed.")

    return state