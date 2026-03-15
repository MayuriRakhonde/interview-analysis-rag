Interview Analysis RAG System

Problem Statement:
    The system must analyze interview recordings, extract technical questions, generate model answers, and evaluate answer quality.
    The solution should be modular, scalable, and reproducible.

Key Architectural Decisions:

1. Workflow Orchestration:
    Decision - Use LangGraph for pipeline orchestration.
    Reasoning - LangGraph is chosen because it allows stateful orchestration of multiple AI tasks such as transcription, question extraction, answer generation, and evaluation. The graph structure provides clear control over execution order.

2. Speech Transcription:
    Decision - Use Faster-Whisper for audio transcription.
    Reasoning - Faster-Whisper provides efficient and accurate speech-to-text conversion. It can run locally without relying on external APIs and supports GPU acceleration when available.

3. Knowledge Retrieval:
    Decision - Use FAISS as the vector database.
    Reasoning - FAISS offers fast similarity search for embeddings and integrates easily with Python-based RAG pipelines. It is suitable for local development and small-to-medium knowledge bases. Embeddings are generated using Sentence Transformers.

4. LLM Provider:
    Decision - Use OpenRouter API for LLM access.
    Reasoning - OpenRouter provides access to multiple open models through a single API interface. This allows the system to switch models easily depending on availability or rate limits.

5. Retrieval-Augmented Generation:
    Decision - Use a simple RAG pipeline for answer generation.
    Reasoning - Instead of relying solely on the LLM’s internal knowledge, the system retrieves relevant information from a knowledge base and passes it to the model during generation. This improves factual accuracy and reduces hallucinations.

6. Evaluation Metrics:
    Decision - Evaluate generated answers using three RAG metrics: Faithfulness, Relevance, Context Precision
    Reasoning - These metrics provide a quick indication of how well the generated answer aligns with the retrieved context and the original question.

7. Report Generation:
    Decision - Generate a JSON report as the final output.
    Reasoning - JSON format makes the output easy to store, inspect, and integrate with other systems. The report includes extracted questions, generated answers, and evaluation metrics.