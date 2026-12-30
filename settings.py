import json
from pathlib import Path

FILE = Path(__file__).resolve().parent / "settings.json"

def load_language() -> str:
    try:
        return json.loads(FILE.read_text(encoding="utf-8")).get("language", "ru")
    except (OSError, json.JSONDecodeError):
        return "ru"

def save_language(lang: str) -> None:
    FILE.write_text(
        json.dumps({"language": lang}, ensure_ascii=False), encoding="utf-8"
    )