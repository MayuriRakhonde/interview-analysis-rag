Overview:
    This project demonstrates an automated pipeline that analyzes a recorded technical interview. The system takes an audio recording of an interview, transcribes the speech, identifies the interviewer’s questions, generates reference answers using a Retrieval-Augmented Generation (RAG) pipeline, and finally evaluates the generated answers using simple RAG quality metrics.
    The goal of the demo is to show how different AI components such as speech recognition, large language models, vector search, and evaluation metrics can be combined into a single workflow.
    The pipeline is orchestrated using LangGraph to ensure each step runs in a defined order and shares state between stages.

End-to-End Pipeline:
    The system processes the interview recording in the following stages.
    1. Audio Transcription:
        The first step is converting the interview audio into text. The Faster-Whisper model is used for transcription. It runs locally and produces a full transcript of the conversation. The transcript is saved in the data/transcripts directory so that repeated runs do not require re-transcription.

        Example output: data/transcripts/interview_sample.txt

        This transcript becomes the input for the next stage.

    2. Question Extraction:
        Once the transcript is generated, the system extracts the interview questions.
        An LLM is used to analyze the transcript and identify meaningful technical questions asked by the interviewer. The output is a list of cleaned questions rather than raw conversational sentences.

        Example extracted questions:
        1. What is a Large Language Model?
        2. How does Retrieval-Augmented Generation improve answer accuracy?
        3. What role does a vector database play in a RAG system?

        This step ensures that only relevant questions are passed into the answer generation stage.

    3. Retrieval-Augmented Answer Generation:
        After extracting questions, the system generates reference answers.
        For each question:
        - Relevant context is retrieved from a knowledge base.
        - The retrieved context is passed to the LLM along with the question.
        - The LLM generates a short, structured answer.

        The retrieval step uses:
        - FAISS vector database
        - Sentence Transformer embeddings
        - Semantic similarity search

        Example generated answer:
        RAG combines retrieval and generation by first searching a knowledge base for relevant information and then using that context to generate a response. This helps ground the LLM output in real data and reduces hallucinations.

        The answers are intentionally limited to a few lines so that they resemble concise model answers expected in technical interviews.

    4. RAG Evaluation:
        The generated answers are evaluated using three simple RAG metrics. The evaluation step measures how well the generated answer aligns with the retrieved context.

        Metrics used:
        - Faithfulness: Checks whether the answer is supported by the retrieved context.

        - Relevance: Measures whether the generated answer actually addresses the question.

        - Context Precision: Measures how useful the retrieved context was for generating the answer.

        Each metric is scored between 1 and 5 using an LLM-based evaluator. These metrics give a quick indication of the quality of the RAG pipeline.
        Example:
        Faithfulness: 5
        Relevance: 4
        Context Precision: 4

    5. Report Generation:
        After evaluation, the system produces a structured report in JSON format.

        The report contains:
        - audio file reference
        - transcript file reference
        - extracted questions
        - generated model answers
        - evaluation metrics

        Example report structure:
        {
        "audio_file": "data/audio/interview_sample.mp3",
        "transcript_file": "data/transcripts/interview_sample.txt",
        "total_questions": 2,
        "results": [
            {
            "question": "What is a Large Language Model?",
            "model_answer": "...",
            "rag_metrics": {
                "faithfulness": "5",
                "relevance": "4",
                "context_precision": "4"
            }
            }
        ]
        }

        Reports are stored in: data/reports/


Running the Demo:
    - Place an interview audio file inside: data/audio/
    - Run the pipeline: python src/main.py

    The system will automatically execute all pipeline stages.

    After execution, the report will be available in: data/reports/