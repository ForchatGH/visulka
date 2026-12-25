import json
import os

DATA_DIR = "words"

def get_categories() -> list[str]:
    categories = []
    for file in os.listdir(DATA_DIR):
        if file.endswith(".json"):
            categories.append(os.path.splitext(file)[0])
    return sorted(categories)

def load_category(name: str) -> list:
    file = os.path.join(DATA_DIR, f"{name}.json")
    if not os.path.isfile(file):
        return None
    try:
        with open(file, "r", encoding="utf-8-sig") as f:
            data = json.load(f)
    except (OSError, json.JSONDecodeError):
        return None
    if not isinstance(data, list):
        return None
    return data

def save_category(name: str, data: list) -> None:
    file = os.path.join(DATA_DIR, f"{name}.json")
    with open(file, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def get_words(name: str) -> list[str]:
    data = load_category(name)
    if data is None:
        return []
    return [item["category_name"] for item in data]