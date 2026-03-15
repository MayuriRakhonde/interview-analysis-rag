from question_extraction.dialogue_parser import parse_questions

def test_parse_questions_empty_input():
    result = parse_questions("")
    assert isinstance(result, list)
    assert result == []

def test_parse_questions_returns_list_on_text():
    transcript = """
    Tell me about your Gen AI project.
    Why did you use a vector database?
    What challenges did you face during development?
    """
    result = parse_questions(transcript)
    assert isinstance(result, list)
