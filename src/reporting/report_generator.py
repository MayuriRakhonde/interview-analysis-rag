from pathlib import Path
from config import TRANSCRIPT_DIR

def generate_report(state: dict) -> dict:
    try:
        audio_path = state.get("audio_path", "")
        audio_stem = Path(audio_path).stem if audio_path else "unknown"

        transcript_file = TRANSCRIPT_DIR / f"{audio_stem}.txt"

        questions = state.get("questions", [])
        model_answers = state.get("model_answers", [])
        rag_evaluation = state.get("rag_evaluation", [])

        results = []
        for i, question in enumerate(questions):
            item = {
                "question_no": i + 1,
                "question": question,
                "model_answer": model_answers[i] if i < len(model_answers) else ""
            }
        
            if i < len(rag_evaluation):
                item["rag_metrics"] = {
                    "faithfulness": rag_evaluation[i].get("faithfulness", ""),
                    "relevance": rag_evaluation[i].get("relevance", ""),
                    "context_precision": rag_evaluation[i].get("context_precision", "")
                }
            results.append(item)

        return {
            "audio_file": audio_path,
            "transcript_file": str(transcript_file),
            "total_questions": len(results),
            "results": results
        }

    except Exception as e:
        return {
            "error": f"Report generation error: {e}"
        }