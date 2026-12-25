import customtkinter
import storage
from interfaces.menu import MainMenu
from interfaces.categoies_screen import CategoriesScreen
from interfaces.game_screen import GameScreen

from config import VERSION

class App(customtkinter.CTk):
    def __init__(self):
        super().__init__()
        customtkinter.set_appearance_mode("light")
        self.title(f"Висюлька {VERSION}")
        self.geometry("620x500")
        
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self.menu_frame = MainMenu(self)
        self.categories_frame = CategoriesScreen(self)
        self.game_frame = GameScreen(self)
        
        self.menu_frame.grid(row=0, column=0, sticky="nsew")
        self.categories_frame.grid(row=0, column=0, sticky="nsew")
        self.game_frame.grid(row=0, column=0, sticky="nsew")

        self.show(self.menu_frame)

    def show(self, frame):
        frame.lift()
    
    def open_category(self, name: str):
        words = storage.get_words(name)
        if not words:
            from tkinter import messagebox
            messagebox.showwarning(
                "Категория пуста",
                f"В категории {name} нет слов или файл поврежден"
            )
            return
        self.game_frame.start_game(name, words)
        self.show(self.game_frame)
    
    def restart_game(self):
        self.open_category(self.game_frame.category)