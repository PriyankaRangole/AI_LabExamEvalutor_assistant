from langgraph.graph import StateGraph, END
from graph.state import *
from agents.question_analyzer_agent import *
from agents.code_analyzer import *
from agents.evalution_agent import *
from agents.mark_calculator_agent import *
from agents.markdown_report_agent import *
from agents.prompt_builder_agent import *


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
