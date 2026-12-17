import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = "gemini-3.5-flash-lite"

APUNTES_FILE = BASE_DIR / "data" / "apuntes.txt"
MEMORY_FILE = BASE_DIR / "data" / "memoria.json"

PORT = int(os.getenv("PORT", 7860))