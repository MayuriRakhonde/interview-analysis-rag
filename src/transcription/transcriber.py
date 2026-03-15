import os
from pathlib import Path
from faster_whisper import WhisperModel
from config import TRANSCRIPT_DIR

# Disable HF symlinks (Windows fix)
os.environ["HF_HUB_ENABLE_SYMLINKS"] = "0"

# Detect device automatically
import torch
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
print(f"[INFO] Using device: {DEVICE}")

# Load Whisper model once
print("[INFO] Loading Whisper model (medium)...")
WHISPER_MODEL = WhisperModel("medium", device=DEVICE)

# Transcription function
def transcribe_audio(audio_path):
    """
    Transcribes the given audio file using Whisper and caches the transcript.
    Args:
        audio_path (str | Path): Path to the audio file.
    Returns:
        str: Transcribed text.
    """
    transcript = ""
    try:
        audio_path = Path(audio_path)
        transcript_file = TRANSCRIPT_DIR / f"{audio_path.stem}.txt"

        # STEP 1: Load cached transcript if it exists
        if transcript_file.exists():
            print(f"[STEP] Loading existing transcript: {transcript_file}")
            with open(transcript_file, "r", encoding="utf-8") as f:
                transcript = f.read()
            return transcript.strip()

        # STEP 2: Run Whisper transcription
        print(f"[STEP] Transcription started for {audio_path.name}")
        segments, _ = WHISPER_MODEL.transcribe(str(audio_path))

        transcript = " ".join(seg.text.strip() for seg in segments)
        transcript = transcript.strip()

        if not transcript:
            raise RuntimeError("Whisper returned empty transcript")
        
        print("[STEP] Transcription completed")

        # STEP 3: Save transcript to cache
        with open(transcript_file, "w", encoding="utf-8") as f:
            f.write(transcript)
        print(f"[STEP] Transcript saved to {transcript_file}")

    except Exception as e:
        print("[ERROR] Transcription failed:", e)
    return transcript.strip()