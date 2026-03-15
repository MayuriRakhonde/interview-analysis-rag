from pathlib import Path
from config import TRANSCRIPT_DIR


def test_transcript_cache_file_path():
    audio_path = Path("data/audio/2025_05_29_17_01_16_1.mp3")
    transcript_file = TRANSCRIPT_DIR / f"{audio_path.stem}.txt"

    expected_name = "2025_05_29_17_01_16_1.txt"
    assert transcript_file.name == expected_name
