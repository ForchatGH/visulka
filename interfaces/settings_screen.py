import customtkinter

import i18n
from i18n import i18n

LANG_CODES = {"ru": "lang_ru", "en": "lang_en"}
THEME_CODES = {"light": "theme_light", "dark": "theme_dark"}

class SettingsScreen(customtkinter.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)

        customtkinter.CTkLabel(
            self, text=i18n.tr("settings_title"), font=("Arial", 24, "bold")
        ).pack(pady=20)

        customtkinter.CTkLabel(
            self, text=i18n.tr("settings_language"), font=("Arial", 16)
        ).pack(pady=(10, 0))

        self.lang_menu = customtkinter.CTkOptionMenu(
            self,
            values=[i18n.tr(c) for c in LANG_CODES.values()],
            command=self._change_langeage,
        )
        self.lang_menu.set(i18n.tr(LANG_CODES[i18n.get_language()]))
        self.lang_menu.pack(pady=6)

        customtkinter.CTkLabel(
            self, text=i18n.tr("settings_theme"), font=("Arial", 16)
        ).pack(pady=(16, 0))

        self.theme_menu = customtkinter.CTkOptionMenu(
            self,
            values=[i18n.tr(c) for c in THEME_CODES.values()],
            command=self._change_theme,
        )
        self.theme_menu.set(i18n.tr(THEME_CODES[customtkinter.get_appearance_mode().lower()]))
        self.theme_menu.pack(pady=6)

        customtkinter.CTkButton(
            self, text=i18n.tr("game_back"), width=120,
            command=lambda: self.master.show(self.master.menu_frame)
        ).pack(pady=20)

    def _reverse(self, codes: dict) -> dict:
        return {i18n.tr(v): k for k, v in codes.items()}
    
    def _change_langeage(self, label: str):
        lang = self._reverse(LANG_CODES)[label]
        self.master.set_language(lang, reopen="settings")

    def _change_theme(self, label: str):
        theme = self._reverse(THEME_CODES)[label]
        customtkinter.set_appearance_mode(theme)
        self.master.save_theme(theme)