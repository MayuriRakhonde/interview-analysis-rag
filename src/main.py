import os
import json
from config import AUDIO_DIR
from pathlib import Path

from config import AUDIO_DIR, REPORT_DIR
from agent.workflow import build_workflow
from rag.ingest import build_vector_store
from evaluation.simple_rag_eval import run_simple_rag_evaluation
from reporting.report_generator import generate_report

def main():
    print("\nInterview AI Pipeline\n")

    try:
        print("Preparing vector store from knowledge base...")
        vector_ok = build_vector_store()

        if not vector_ok:
            print("Vector store is unavailable. Stopping pipeline.")
            return

        print("Vector store ready\n")

    except Exception as e:
        print(f"Error while preparing vector store: {e}")
        return

    try:
        print("Initializing agent workflow...")
        workflow = build_workflow()
        print("Workflow initialized\n")

    except Exception as e:
        print(f"Workflow initialization failed: {e}")
        return

    try:
        if not AUDIO_DIR.exists():
            print(f"Audio directory not found: {AUDIO_DIR}")
            return

        audio_files = [
            f for f in os.listdir(AUDIO_DIR)
            if f.endswith((".mp3", ".wav", ".m4a"))
        ]

        if not audio_files:
            print("No audio files found in audio directory.")
            return

        print(f"Found {len(audio_files)} audio file(s)\n")

    except Exception as e:
        print("Failed reading audio directory:", e)
        return

    for audio in audio_files[:]:
        try:
            audio_path = AUDIO_DIR / audio
            print(f"\nProcessing audio file: {audio_path}")

            state = {
                "audio_path": str(audio_path)
            }

            print("Starting workflow...")
            result = workflow.invoke(state)
            print("Workflow finished")

            questions = result.get("questions", [])
            model_answers = result.get("model_answers", [])

            if not questions or not model_answers:
                raise RuntimeError("Missing questions or model answers after workflow execution")

            print("[STEP] Running RAG evaluation metrics...")

            rag_metrics = []
            rag_metrics = run_simple_rag_evaluation(
                    questions,
                    model_answers
                )
                
            result["rag_evaluation"] = rag_metrics
            print("[STEP] RAG evaluation completed\n")

            report = generate_report(result)

            audio_name = Path(audio_path).stem
            report_file = REPORT_DIR / f"{audio_name}_report.json"

            with open(report_file, "w", encoding="utf-8") as f:
                json.dump(report, f, indent=4)

            print("\nReport saved:", report_file)

        except Exception as e:
            print(f"Error processing {audio}: {e}")

    print("\nPipeline execution completed\n")

if __name__ == "__main__":
    main()