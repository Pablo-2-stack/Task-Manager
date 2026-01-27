import tkinter as tk
from tkinter import ttk
import customtkinter as ctk


#Frame for displaying tasks

class TasksFrame(ctk.CTkFrame):
    def __init__(self, parent, **kwargs):
        super().__init__(parent,  **kwargs)
        self.build_tasks_frame()
    
    def build_tasks_frame(self):
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=1)
        self.grid_rowconfigure(3, weight=1)
        self.grid_rowconfigure(4, weight=1)
        self.grid_columnconfigure(0, weight=1)

        
        title_label = ctk.CTkLabel(self, text="Your tasks for today", font=("Segoe UI", 20, "bold"))
        title_label.grid(row=0, column=0, pady=10)

        self.sort_options_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.sort_options_frame.grid_columnconfigure(0, weight=1)
        self.sort_options_frame.grid_columnconfigure(1, weight=1)
        self.sort_options_frame.grid(row=1, column=0, pady=10, sticky='ew')


        select_sorted = ctk.CTkComboBox(self.sort_options_frame, width=200, values=["Sort by Creation Date", "Sort by Priority",  "Sort by Category"], state="readonly")
        select_sorted.set("Sort by Creation Date")
        select_sorted.grid(pady=20, column=0, row=0, padx=0)

        select_sorted_apply = ctk.CTkButton(self.sort_options_frame, text="Apply", font=("Segoe UI", 15, "bold"),
                                            fg_color="#008CBA",
                                            hover_color="#007bb5",
                                            text_color="white")
        select_sorted_apply.grid(pady=10, column=1, row=0, padx=0)

        check_button = ctk.CTkCheckBox(self, text="Sample Task 1", font=("Segoe UI", 17, "normal"))
        check_button.grid(row=2, column=0, sticky='w', padx=20, pady=5)
        check_button2 = ctk.CTkCheckBox(self, text="Sample Task 2", font=("Segoe UI", 17, "normal"))
        check_button2.grid(row=3, column=0, sticky='w', padx=20, pady=5)
        check_button3 = ctk.CTkCheckBox(self, text="Sample Task 3", font=("Segoe UI", 17, "normal"))
        check_button3.grid(row=4, column=0, sticky='w', padx=20, pady=5)