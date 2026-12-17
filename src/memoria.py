import json

from src.config import MEMORY_FILE

MAX_MEMORY = 20

def load_memory():
    if not MEMORY_FILE.exists():
        return []
    try:
        return json.loads(MEMORY_FILE.read_text(encoding="utf-8"))
    except Exception:
        return []

def save_memory(memory):
    memory = memory[-MAX_MEMORY:]
    MEMORY_FILE.write_text(json.dumps(memory, indent=4, ensure_ascii=False), encoding="utf-8")