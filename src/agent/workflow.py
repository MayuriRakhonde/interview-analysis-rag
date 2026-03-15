from langgraph.graph import StateGraph, END
from agent.state import InterviewState
from agent.nodes import (
    transcription_node,
    question_extraction_node,
    rag_node
)

def build_workflow():
    workflow = StateGraph(InterviewState)

    workflow.add_node("transcribe", transcription_node)
    workflow.add_node("extract_questions", question_extraction_node)
    workflow.add_node("generate_answers", rag_node)

    workflow.set_entry_point("transcribe")

    workflow.add_edge("transcribe", "extract_questions")
    workflow.add_edge("extract_questions", "generate_answers")
    workflow.add_edge("generate_answers", END)

    return workflow.compile()