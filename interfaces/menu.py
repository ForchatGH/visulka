import customtkinter
import tkinter.messagebox
import storage
from i18n import i18n

class MainMenu(customtkinter.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)
        title = customtkinter.CTkLabel(
            self, text=i18n.tr("menu_title"), font=("Arial", 24, "bold")
        )
        title.pack(pady=40)

        btn_start = customtkinter.CTkButton(
            self, text=i18n.tr("menu_start"), width=220, height=45,
            font=("Arial", 16),
            command=lambda: self.master.show(self.master.categories_frame)
        )
        btn_start.pack(pady=8)

        btn_settings = customtkinter.CTkButton(
            self, text=i18n.tr("menu_settings"), width=220, height=45,
            font=("Arial", 16),
            command=lambda: self.master.show(self.master.settings_frame)
        )
        btn_settings.pack(pady=8)

        btn_exit = customtkinter.CTkButton(
            self, text=i18n.tr("menu_exit"), width=220, height=45,
            font=("Arial", 16),
            fg_color="#B0413E", hover_color="#8C3230",
            command=self.confirm_exit
        )
        btn_exit.pack(pady=8)
    
    def confirm_exit(self):
        if tkinter.messagebox.askyesno(
            i18n.tr("exit_title"),
            i18n.tr("exit_question")
            ):
            self.master.destroy()