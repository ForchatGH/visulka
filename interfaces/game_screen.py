import random
from pathlib import Path

from i18n import i18n
import customtkinter
from tkinter import messagebox
from PIL import Image

ASSETS = Path(__file__).resolve().parent.parent / "img"
MAX_MISTAKES = 6

ROWS = ["йцукенгшщзхъ", "фывапролдж", "ячсмитьбю"]

class GameScreen(customtkinter.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)

        self.images = [
            customtkinter.CTkImage(
                Image.open(ASSETS / f"Death_{i}.png"), size=(180, 180)
            )
            for i in range(MAX_MISTAKES + 1)
        ]
    def start_game(self, category: str, words: list[str]):
        for widget in self.winfo_children():
            widget.destroy()

        self.category = category
        self.word = random.choice(words).lower()
        self.opened = set()
        self.mistakes = 0
        self.letter_buttons = {}
        self._build_ui()

    def _build_ui(self):
        customtkinter.CTkButton(
            self, text=i18n.tr("game_back"), width=120,
            command=lambda: self.master.show(self.master.categories_frame)
        ).pack(pady=(10, 4))

        body = customtkinter.CTkFrame(self, fg_color="transparent")
        body.pack(pady=4)

        self.image_label = customtkinter.CTkLabel(body, image=self.images[0], text="")
        self.image_label.pack(side="left", padx=15)

        self.word_label = customtkinter.CTkLabel(
            body, text=self._mask(), font=("Courier", 28, "bold")
        )
        self.word_label.pack(side="left", padx=15)

        keyboard = customtkinter.CTkFrame(self, fg_color="transparent")
        keyboard.pack(pady=8)
        for r, row in enumerate(ROWS):
            for c, letter in enumerate(row):
                btn = customtkinter.CTkButton(
                    keyboard, text=letter, width=38, height=38,
                    command=lambda l=letter: self.guess(l)
                )
                btn.grid(row=r, column=c, padx=2, pady=2)
                self.letter_buttons[letter] = btn
        
        self.restart_btn = customtkinter.CTkButton(
            self, text=i18n.tr("game_again"), width=140,
            command=self.master.restart_game
        )
        self.restart_btn.pack(pady=6)
    
    def _mask(self) -> str:
        return " ".join(
            ch if ch in self.opened else "*" for ch in self.word
        )

    def guess(self, letter: str):
        btn = self.letter_buttons[letter]
        btn.configure(state="disabled")

        if letter in self.word:
            self.opened.add(letter)

            btn.configure(fg_color="#2E7D32", hover_color="#2E7D32")
            self.word_label.configure(text=self._mask())
            if all(ch in self.opened for ch in self.word):
                self._end_game(win=True)
        else:
            self.mistakes += 1
            self.image_label.configure(
                image=self.images[min(self.mistakes, MAX_MISTAKES)]
            )
            if self.mistakes >= MAX_MISTAKES:
                self._end_game(win=False)
    
    def _end_game(self, win: bool):
        for b in self.letter_buttons.values():
            b.configure(state="disabled")
        
        if win:
            messagebox.showinfo(
                i18n.tr("game_win_title"),
                i18n.tr("game_win_msg", word=self.word.capitalize())
            )
        else:
            messagebox.showinfo(
                i18n.tr("game_lose_title"),
                i18n.tr("game_lose_msg", word=self.word.capitalize())
            )