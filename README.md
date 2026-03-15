Project Overview:
    This project builds an AI powered system that analyzes recorded interview audio and extracts technical interview questions. The system then generates model answers using a Retrieval Augmented Generation (RAG) pipeline and evaluates the response quality. The solution is implemented using LangGraph for workflow orchestration and integrates Whisper for transcription and OpenRouter LLMs for reasoning tasks.

System Pipeline:
Pipeline Steps
1. Audio Transcription
   - Whisper model converts interview audio into text.

2. Question Extraction
   - An LLM identifies interviewer questions from the transcript.

3. RAG Answer Generation
   - Relevant knowledge is retrieved from a vector database (FAISS).
   - The LLM generates concise model answers.

4. RAG Evaluation
   - Faithfulness
   - Relevance
   - Context Precision

5. Report Generation
   - Final JSON report containing questions, model answers, and evaluation metrics.

Tech Stack:
    - Python
    - LangGraph
    - FAISS
    - HuggingFace Embeddings
    - Faster Whisper
    - OpenRouter LLM APIs

How to Run:
    1. Install dependencies:
        pip install -r requirements.txt

    2. Add environment variables:
        OPENROUTER_API_KEY=xxxx
        OPENROUTER_MODEL=nvidia/nemotron-nano-9b-v2:free

    3. Place interview audio in:
        data/audio/

    4. Run pipeline:
        python src/main.py or python -m src/main

    5. Example Output:
        {
        "question": "What is RAG?",
        "model_answer": "...",
        "rag_metrics": {
            "faithfulness": "5",
            "relevance": "4",
            "context_precision": "4"
        }
        }