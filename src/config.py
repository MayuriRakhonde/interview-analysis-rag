import os
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
AUDIO_DIR = DATA_DIR / "audio"
KB_DIR = DATA_DIR / "knowledge_base"
TRANSCRIPT_DIR = DATA_DIR / "transcripts"
VECTOR_DIR = DATA_DIR / "vector_store"
REPORT_DIR = DATA_DIR / "reports"

TRANSCRIPT_DIR.mkdir(parents=True, exist_ok=True)
VECTOR_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
if not OPENROUTER_API_KEY:
    raise ValueError("OPENROUTER_API_KEY missing in .env")

HF_TOKEN = os.getenv("HF_TOKEN")
if not HF_TOKEN:
    raise ValueError("HF_TOKEN missing in .env")

OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL")
print(f"Using model: {OPENROUTER_MODEL}")