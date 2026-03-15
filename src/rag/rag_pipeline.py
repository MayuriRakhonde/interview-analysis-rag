from rag.retriever import retrieve_context
from llm.openrouter_client import call_llm

def generate_model_answer(question: str) -> str:
    """
    Generate concise model answer using RAG.
    """
    if not question or not question.strip():
        return ""

    try:
        print("\n[STEP] Running RAG retrieval")

        context = retrieve_context(question)

        if not context:
            print("No context retrieved")

        print("[DEBUG] Retrieved context length:", len(context))

        prompt = f"""
        You are a senior technical interviewer.

        Use the knowledge base context below to answer the interview question.

        Context:
        {context}

        Question:
        {question}

        Instructions:
        - Answer in 3 to 4 lines only
        - Keep it concise and professional
        - Focus only on the direct answer
        - Do not add headings or bullet points unless necessary
"""

        print("[STEP] Calling LLM for model answer...")
        response = call_llm(prompt)
        print("[STEP] RAG answer generation completed")

        return response.strip()

    except Exception as e:
        print("RAG error:", e)
        return ""