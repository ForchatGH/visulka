TRANSLATIONS = {
    "ru": {
        "menu_title": "Главное меню",
        "menu_start": "Старт",
        "menu_settings": "Настройки",
        "menu_exit": "Выход",
        "exit_title": "Выход",
        "exit_question": "Хотите выйти?",
        "categories_title": "Выберите категорию",
        "categories_broken": "{name} (повреждён)",
        "categories_broken_title": "Файл повреждён",
        "categories_broken_msg": "Файл <{name}.json> повреждён или не соответствует формату",
        "category_empty_title": "Категория пуста",
        "category_empty_msg": "В категории {name} нет слов или файл повреждён.",
        "game_back": "<- Назад",
        "game_again": "Ещё раз",
        "game_win_title": "Победа!",
        "game_win_msg": "Вы отгадали слово: {word}",
        "game_lose_title": "Проигрыш",
        "game_lose_msg": "Слово было: {word}",
        "settings_title": "Настройки",
        "settings_language": "Язык",
        "settings_theme": "Тема",
        "theme_light": "Светлая",
        "theme_dark": "Тёмная",
        "lang_ru": "Русский",
        "lang_en": "English",
    },
    "en": {
        "menu_title": "Main menu",
        "menu_start": "Start",
        "menu_settings": "Settings",
        "menu_exit": "Exit",
        "exit_title": "Exit",
        "exit_question": "Do you want to quit?",
        "categories_title": "Choose a category",
        "categories_broken": "{name} (broken)",
        "categories_broken_title": "File is broken",
        "categories_broken_msg": "File <{name}.json> is broken or has wrong format.",
        "category_empty_title": "Empty category",
        "category_empty_msg": "Category {name} has no words or the file is broken.",
        "game_back": "<- Back",
        "game_again": "Play again",
        "game_win_title": "You win!",
        "game_win_msg": "You guessed the word: {word}",
        "game_lose_title": "You lost",
        "game_lose_msg": "The word was: {word}",
        "settings_title": "Settings",
        "settings_language": "Language",
        "settings_theme": "Theme",
        "theme_light": "Light",
        "theme_dark": "Dark",
        "lang_ru": "Русский",
        "lang_en": "English"
    },
}

class I18n:
    def __init__(self, translations: dict, default: str):
        self.translations = translations
        self.language = default

    def set_language(self, lang: str) -> None:
        if lang in self.translations:
            self.language = lang
    
    def get_language(self) -> str:
        return self.language

    def tr(self, key: str, **kwargs) -> str:
        text = self.translations.get(self.language, {}).get(key, key)
        return text.format(**kwargs) if kwargs else text

def _default_language() -> str:
    try:
        import settings
        return settings.load_language()
    except Exception:
        return "ru"

i18n = I18n(TRANSLATIONS, _default_language())