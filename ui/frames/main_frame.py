import tkinter as tk 
from tkinter import ttk
import customtkinter as ctk
from ui.frames.options_frame import options_Frame
from ui.frames.welcome_frame import WelcomeFrame
from ui.frames.tasks_frame import TasksFrame

class MainFrame(ctk.CTkFrame):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, fg_color="transparent", **kwargs)
        self.build_main_frame()
    

    def build_main_frame(self):
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self.welcome_frame = WelcomeFrame(self) 
        self.welcome_frame.grid(row=0, column=0, sticky='ew')

        self.bottom_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.bottom_frame.grid(row=1, column=0, sticky='nsew', padx=10)

        self.bottom_frame.grid_columnconfigure(0, weight=1 )
        self.bottom_frame.grid_columnconfigure(1, weight=0 )

        self.tasks_frame = TasksFrame(self.bottom_frame)
        self.tasks_frame.grid(row=0, column=0, padx=25, pady=0, sticky='ew')

        self.options_frame = options_Frame(self.bottom_frame)
        self.options_frame.grid(row=0, column=1, padx=25, pady=0, sticky='ew')