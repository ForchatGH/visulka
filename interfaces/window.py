import customtkinter
from tkinter import messagebox

import storage
import settings
import i18n
from i18n import i18n
from config import VERSION
from interfaces.menu import MainMenu
from interfaces.categoies_screen import CategoriesScreen
from interfaces.game_screen import GameScreen
from interfaces.settings_screen import SettingsScreen

from config import VERSION

class App(customtkinter.CTk):
    def __init__(self):
        super().__init__()
        customtkinter.set_appearance_mode(settings.load_theme())
        self.title(f"Висюлька {VERSION}")
        self.geometry("620x500")
        
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self._build_frames()
        
    def _build_frames(self):
        for attr in ("menu_frame", "categories_frame", "game_frame"):
            if hasattr(self, attr):
                getattr(self, attr).destroy()

        self.menu_frame = MainMenu(self)
        self.categories_frame = CategoriesScreen(self)
        self.game_frame = GameScreen(self)
        self.settings_frame = SettingsScreen(self)
        
        self.menu_frame.grid(row=0, column=0, sticky="nsew")
        self.categories_frame.grid(row=0, column=0, sticky="nsew")
        self.game_frame.grid(row=0, column=0, sticky="nsew")
        self.settings_frame.grid(row=0, column=0, sticky="nsew")

        self.show(self.menu_frame)
    
    def set_language(self, lang: str, reopen: str | None = None):
        i18n.set_language(lang)
        settings.save_language(lang)
        self._build_frames()

        if reopen:
            frames = {
                "menu": self.menu_frame,
                "categories": self.categories_frame,
                "game": self.game_frame,
                "settings": self.settings_frame
            }
            self.show(frames[reopen])
    
    def save_theme(self, theme: str):
        customtkinter.set_appearance_mode(theme)
        settings.save_theme(theme)

    def show(self, frame):
        frame.lift()
    
    def open_category(self, name: str):
        words = storage.get_words(name)
        if not words:
            messagebox.showwarning(
                i18n.tr("category_empty_title"),
                i18n.tr("category_empty_msg", name=name)
            )
            return
        self.game_frame.start_game(name, words)
        self.show(self.game_frame)
    
    def restart_game(self):
        self.open_category(self.game_frame.category)