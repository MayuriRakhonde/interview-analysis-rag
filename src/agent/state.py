from typing import TypedDict, List

class InterviewState(TypedDict, total=False):
    audio_path: str
    transcript: str
    questions: List[str]
    model_answers: List[str]
    report: dict