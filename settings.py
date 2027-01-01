import json
import sys
from pathlib import Path

def _settings_file() -> Path:
    if getattr(sys, "frozen", False):
        base = Path.home() / "visulka"
        base.mkdir(exist_ok=True)
        return base / "settings.json"
    return Path(__file__).resolve().parent / "settings.json"

FILE = _settings_file()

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
    FILE.parent.mkdir(parents=True, exist_ok=True)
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
    data = _load()
    data["theme"] = theme
    _save(data)