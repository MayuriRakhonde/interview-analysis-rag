from reporting.report_generator import generate_report


def test_generate_report_structure():
    state = {
        "audio_path": "data/audio/sample.mp3",
        "questions": [
            "What is RAG?",
            "Why use FAISS?"
        ],
        "model_answers": [
            "RAG combines retrieval and generation.",
            "FAISS enables efficient similarity search."
        ]
    }

    report = generate_report(state)

    assert isinstance(report, dict)
    assert "audio_file" in report
    assert "transcript_file" in report
    assert "total_questions" in report
    assert "results" in report
    assert report["total_questions"] == 2
    assert isinstance(report["results"], list)
