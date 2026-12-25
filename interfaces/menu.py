import customtkinter
import tkinter.messagebox
import storage

class MainMenu(customtkinter.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)
        title = customtkinter.CTkLabel(
            self, text="Главное меню", font=("Arial", 24, "bold")
        )
        title.pack(pady=40)

        btn_start = customtkinter.CTkButton(
            self, text="Старт", width=220, height=45,
            font=("Arial", 16),
            command=lambda: self.master.show(self.master.categories_frame)
        )
        btn_start.pack(pady=8)

        btn_settings = customtkinter.CTkButton(
            self, text="Настройки", width=220, height=45,
            font=("Arial", 16)
        )
        btn_settings.pack(pady=8)

        btn_exit = customtkinter.CTkButton(
            self, text="Выход", width=220, height=45,
            font=("Arial", 16),
            fg_color="#B0413E", hover_color="#8C3230",
            command=self.confirm_exit
        )
        btn_exit.pack(pady=8)
    
    def confirm_exit(self):
        if tkinter.messagebox.askyesno("Выход", "Хотите выйти?"):
            self.master.destroy()