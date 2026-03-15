from pathlib import Path
import json

from transcription.transcriber import transcribe_audio
from question_extraction.dialogue_parser import parse_questions
from rag.rag_pipeline import generate_model_answer

def transcription_node(state):
    try:
        transcript = transcribe_audio(state["audio_path"])
        if not transcript:
            raise RuntimeError("Transcription failed or returned empty transcript")
        return {"transcript": transcript}

    except Exception as e:
        print("Transcription failed:", e)
        return {"transcript": ""}

def question_extraction_node(state):
    try:
        print("\n[STEP] Extracting questions from transcript")

        transcript = state.get("transcript", "")
        questions = parse_questions(transcript)

        print(f"[DEBUG] Extracted {len(questions)} question(s)")

        return {"questions": questions}

    except Exception as e:
        print("Question extraction failed:", e)
        return {"questions": []}


def rag_node(state):
    try:
        print("\n[STEP] Generating model answers")

        questions = state.get("questions", [])
        model_answers = []

        for i, q in enumerate(questions, start=1):
            print(f"[DEBUG] Generating answer for question {i}")
            answer = generate_model_answer(q)

            if not answer:
                raise RuntimeError(f"Model answer generation failed for question {i}")
            
            model_answers.append(answer)

        return {"model_answers": model_answers}

    except Exception as e:
        print("RAG/model answer generation failed:", e)
        return {"model_answers": []}

    except Exception as e:
        print("Report generation failed:", e)
        return {"report": {"error": "Report generation failed"}}