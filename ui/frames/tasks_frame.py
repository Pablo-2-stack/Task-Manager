import tkinter as tk
from tkinter import ttk

#Frame for displaying tasks

class TasksFrame(tk.Frame):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        self.build_tasks_frame()
    
    def build_tasks_frame(self):
        
        title_label = tk.Label(self, text="Your tasks for today", font=("Segoe UI", 20, "bold"))
        title_label.pack(pady=10)
        
        check_button = tk.Checkbutton(self, text="Sample Task 1", font=("Segoe UI", 17, "normal"), selectcolor="green")
        check_button.pack(anchor='w', padx=20, pady=5)
        check_button2 = tk.Checkbutton(self, text="Sample Task 2", font=("Segoe UI", 17, "normal"), selectcolor="green")
        check_button2.pack(anchor='w', padx=20, pady=5)
        check_button3 = tk.Checkbutton(self, text="Sample Task 3", font=("Segoe UI", 17, "normal"), selectcolor="green")
        check_button3.pack(anchor='w', padx=20, pady=5)
