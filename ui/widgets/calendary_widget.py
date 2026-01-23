import tkinter as tk
from tkinter import ttk


class CalendarioWidget(tk.Frame):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        self.date_select = None
        self.build_widget()
    
    def build_widget(self):

        tk.Label(self, text="Select Date", font=("Segoe UI", 15, "bold")).pack(pady=5)
        self.label_date = tk.Label(self, text="Enero 2026", font=("Segoe UI", 18))
        self.label_date.pack(pady=5)

        frame_days = tk.Frame(self)
        frame_days.pack(pady=10)

        days_of_week = ["L", "T", "W", "T", "F", "S", "S"]

        for i, day in enumerate(days_of_week):
            tk.Label(frame_days, text=day, font=("Arial", 9, "bold")).grid(row=0, column=i)

        for i in range(1,32):
            row = (i-1)//7 + 1
            col = (i-1)%7
            butt = tk.Button(frame_days, text=str(i), width=3, command=lambda d=i: self.date_select(d))
            butt.grid(row=row, column=col, padx=2, pady=2)

        def date_select(self, day):
            self.date_select = day
            print(f"Selected date: {day} Enero 2026")

            if hasattr(self, 'callback_selected'):
                self.callback_selected(day)