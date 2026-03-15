from llm.openrouter_client import call_llm
from rag.retriever import retrieve_context

def _score_metric(metric_name: str, question: str, context: str, answer: str) -> str:
    """
    Ask the LLM to score one metric from 1 to 5.
    Returns plain text score.
    """
    try:
        prompt = f"""
        You are evaluating a RAG pipeline.

        Metric: {metric_name}

        Question:
        {question}

        Retrieved Context:
        {context}

        Generated Answer:
        {answer}

        Instructions:
        - Give only one score from 1 to 5
        - 1 = very poor
        - 5 = excellent
        - Return only the number
        """
        result = call_llm(prompt)
        return result.strip()

    except Exception as e:
        print(f"{metric_name} scoring failed:", e)
        return ""


def run_simple_rag_evaluation(questions: list[str], model_answers: list[str]) -> list[dict]:
    """
    Runs lightweight RAG evaluation on the generated outputs.
    """
    results = []

    try:
        for i, question in enumerate(questions):
            answer = model_answers[i] if i < len(model_answers) else ""
            context = retrieve_context(question)

            faithfulness = _score_metric("faithfulness", question, context, answer)
            relevance = _score_metric("relevance", question, context, answer)
            context_precision = _score_metric("context precision", question, context, answer)

            results.append({
                "question_no": i + 1,
                "question": question,
                "faithfulness": faithfulness,
                "relevance": relevance,
                "context_precision": context_precision
            })

    except Exception as e:
        print("RAG evaluation failed:", e)

    return results
