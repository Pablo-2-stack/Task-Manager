import tkinter as tk
from tkinter import ttk
import customtkinter as ctk
from tkcalendar import DateEntry
from datetime import datetime

class CalendarioWidget(ctk.CTkFrame):
    def __init__(self, parent, on_date_selected=None, **kwargs):
        super().__init__(parent, fg_color="transparent", **kwargs)
        self.date_select = tk.StringVar()
        self.callback_selected = on_date_selected
        self.build_widget()
    
    def build_widget(self):

        self.label_date = ctk.CTkLabel(self, text=datetime.today().strftime("%B %Y"), font=("Segoe UI", 18))
        self.label_date.pack(pady=5)

        self.entry_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.entry_frame.pack(pady=5)
        
        self.dateentry = DateEntry(
            self.entry_frame,
            textvariable=self.date_select,
            width=20,
            background="#195c72",
            foreground='white',
            borderwidth=1,
            font=("Segoe UI", 12),
            year=datetime.today().year,
            month=datetime.today().month,
            day=datetime.today().day,
            showweeknumbers=False,
            selectbackground="#013c4f",
            cursor="hand2",
            state = "readonly"
        )
        self.dateentry.pack(pady=5)
        self.dateentry.bind("<<DateEntrySelected>>", self.on_date_change)

    def get_date(self):
        return self.dateentry.get_date()
    
    def on_date_change(self, event):
        try:
            selected_date = self.get_date()
            print(f"Selected date: {selected_date}")
            if selected_date:
                month_year = selected_date.strftime("%B %Y")
                self.label_date.configure(text=month_year)
                
                if self.callback_selected:
                    self.callback_selected(selected_date)
        except Exception as e:
            print(f"Error updating date: {e}")
    