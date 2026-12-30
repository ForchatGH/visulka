import customtkinter
from tkinter import messagebox

import storage
from i18n import i18n

class CategoriesScreen(customtkinter.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)

        title = customtkinter.CTkLabel(
            self, text=i18n.tr("categories_title"), font=("Arial", 20, "bold")
        )
        title.pack(pady=20)

        scroll = customtkinter.CTkScrollableFrame(self)
        scroll.pack(padx=20, pady=10, fill="both", expand=True)

        for name in storage.get_categories():
            words = storage.load_category(name)
            if words is None:
                btn = customtkinter.CTkButton(
                    scroll, text=i18n.tr("categories_broken", name=name), width=220, height=40,
                    fg_color="#B0413E", hover_color="#8C3230",
                    command=lambda n=name: self.warn_broken(n)
                )
            else:
                btn = customtkinter.CTkButton(
                    scroll, text=name, width=220, height=40,
                    command=lambda n=name: self.master.open_category(n)
                )
            btn.pack(pady=6)

        customtkinter.CTkButton(
            self, text=i18n.tr("game_back"), width=120,
            command=lambda: self.master.show(self.master.menu_frame)
        ).pack(pady=10)
    
    def warn_broken(self, name: str):
        messagebox.showwarning(
            i18n.tr("categories_broken_title"),
            i18n.tr("categories_broken_msg", name=name)
        )