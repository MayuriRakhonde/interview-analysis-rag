import json
import re
from llm.openrouter_client import call_llm

def _extract_json_array(text: str) -> str:
    if not text:
        return ""

    text = text.strip()
    text = re.sub(r"^```json", "", text, flags=re.IGNORECASE).strip()
    text = re.sub(r"^```", "", text).strip()
    text = re.sub(r"```$", "", text).strip()

    start = text.find("[")
    end = text.rfind("]")

    if start != -1 and end != -1 and end > start:
        return text[start:end + 1]

    return text

# def _fallback_question_extraction(transcript: str) -> list[str]:
#     """
#     Basic heuristic fallback if LLM JSON parsing fails.
#     """
#     try:
#         chunks = transcript.split("?")
#         questions = []

#         for chunk in chunks:
#             chunk = chunk.strip()
#             if len(chunk) < 15:
#                 continue

#             lowered = chunk.lower()

#             # filter obvious non-interview/noise prompts
#             noise_phrases = [
#                 "hold your id card",
#                 "take a screenshot",
#                 "bring it up closer",
#                 "thank you",
#                 "take care"
#             ]

#             if any(p in lowered for p in noise_phrases):
#                 continue

#             questions.append(chunk + "?")

#         # deduplicate
#         unique = []
#         seen = set()
#         for q in questions:
#             key = q.lower()
#             if key not in seen:
#                 seen.add(key)
#                 unique.append(q)

#         return unique[:15]

#     except Exception as e:
#         print("Fallback question extraction failed:", e)
#         return []

def parse_questions(transcript: str) -> list[str]:
    """
    Extract ONLY interviewer questions from transcript.
    Returns list[str].
    """
    if not transcript or not transcript.strip():
        return []

    prompt = f"""
        You are analyzing a job interview transcript.

        Extract ONLY the meaningful interview questions asked by the interviewer.

        Rules:
        - Return ONLY valid JSON
        - Output must be a JSON array of strings
        - Do not include candidate answers
        - Do not include screenshot/ID-card instructions, greetings, filler talk, or closing pleasantries
        - Rewrite noisy ASR text into clean interview questions when possible
        - Maximum 15 questions

        Example output:
        [
        "Can you explain your intelligent document processing project?",
        "Why did you use a vector database in the Excel extraction pipeline?",
        "How did you reduce latency in your solution?"
        ]

        Transcript:
        {transcript}
        """
    raw_response = call_llm(prompt)

    if not raw_response:
        raise RuntimeError("Question extraction LLM returned empty response")

    json_text = _extract_json_array(raw_response)

    if not json_text:
        raise RuntimeError("Question extraction LLM did not return JSON")

    questions = json.loads(json_text)

    if not isinstance(questions, list):
        raise RuntimeError("Question extraction output is not a JSON list")

    cleaned = []
    seen = set()

    for q in questions:
        if isinstance(q, str):
            q = q.strip()
            if len(q) > 10:
                key = q.lower()
                if key not in seen:
                    seen.add(key)
                    cleaned.append(q)

    if not cleaned:
        raise RuntimeError("No valid questions extracted from transcript")

    return cleaned[:15]