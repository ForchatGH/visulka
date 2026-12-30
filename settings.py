import json
from pathlib import Path

FILE = Path(__file__).resolve().parent / "settings.json"

DEFAULTS = {
    "language": "ru",
    "theme": "light",
}

def _load() -> dict:
    try:
        data = json.loads(FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        data = {}
    return data if isinstance(data, dict) else {}

def _save(data: dict) -> None:
    FILE.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")

def load_language() -> str:
    return _load().get("language", DEFAULTS["language"])

def save_language(lang: str) -> None:
    data = _load()
    data["language"] = lang
    _save(data)

def load_theme() -> str:
    return _load().get("theme", DEFAULTS["theme"])

def save_theme(theme: str) -> None:
    data = {}
    data["theme"] = theme
    _save(data)