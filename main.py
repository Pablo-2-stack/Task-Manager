import tkinter as tk
from ui.frames.main_frame import MainFrame
import customtkinter as ctk

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        ctk.set_appearance_mode("light")
        self.title("Task Manager Application")
        self.geometry("1200x600")
        self.main_frame = MainFrame(self)
        self.main_frame.pack(fill='both', expand=True)

if __name__ == "__main__":
    app = App()
    app.mainloop()