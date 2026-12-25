import customtkinter
from tkinter import messagebox

import storage

class CategoriesScreen(customtkinter.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)

        title = customtkinter.CTkLabel(
            self, text="Выбирите категорию", font=("Arial", 20, "bold")
        )
        title.pack(pady=20)

        scroll = customtkinter.CTkScrollableFrame(self)
        scroll.pack(padx=20, pady=10, fill="both", expand=True)

        for name in storage.get_categories():
            words = storage.load_category(name)
            if words is None:
                btn = customtkinter.CTkButton(
                    scroll, text=f"{name} (повреждён)", width=220, height=40,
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
            self, text="<- назад", width=120,
            command=lambda: self.master.show(self.master.menu_frame)
        ).pack(pady=10)
    
    def warn_broken(self, name: str):
        messagebox.showwarning(
            "Файл повреждён",
            f"Файл <{name}.json> повреждён или не соответствует формату."
        )