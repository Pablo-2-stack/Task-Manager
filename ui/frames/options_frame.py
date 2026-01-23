import tkinter as tk
from tkinter import ttk
from ui.widgets.calendary_widget import CalendarioWidget 


#Frame for displaying options and calendar

class options_Frame(tk.Frame):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        self.build_options_frame()
    
    def build_options_frame(self):
        
        #Configure general grid
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=0)

        #Options frame
        self.options_frame = tk.Frame(self)
        self.options_frame.grid_columnconfigure(0, weight=1)
        self.options_frame.grid_columnconfigure(1, weight=1)
        self.options_frame.grid_rowconfigure(0, weight=1)
        self.options_frame.grid_rowconfigure(1, weight=1)
        self.options_frame.grid(row=0, column=0, pady=10, sticky='ew')

        #Calendar frame
        self.calendary_frame = tk.Frame(self)
        self.calendary_frame.grid(row=1, column=0, pady=10, sticky='ew')

        # Buttons in options frame
        option1_button = tk.Button(self.options_frame, text="New Task",  
                                   font=("Segoe UI", 15, "bold"), bg="#4CAF50", fg="white", 
                                   relief=tk.RIDGE, bd=0, activebackground="#45a049", activeforeground="white")
        option1_button.grid(row=0, column=0, pady=5, sticky='ew', padx=5)
        option2_button = tk.Button(self.options_frame, text="Edit task", 
                                   font=("Segoe UI", 15, "bold"), bg="#2196F3", fg="white",
                                   relief=tk.RIDGE, bd=0, activebackground="#1976D2", activeforeground="white")
        option2_button.grid(row=0, column=1, pady=5, sticky='ew', padx=5)
        option3_button = tk.Button(self.options_frame, text="Delete task",
                                   font=("Segoe UI", 15, "bold"), bg="#f44336", fg="white",
                                   relief=tk.RIDGE, bd=0, activebackground="#D32F2F", activeforeground="white")
        option3_button.grid(row=0, column=2, pady=5, sticky='ew', padx=5)

        # Calendar widget in calendar frame
        calendar = CalendarioWidget(self.calendary_frame)
        calendar.pack(fill='both', expand=True)
