import tkinter as tk
import random
from tkinter import ttk

class WelcomeFrame(tk.Frame):

    phrase = ["Today is your moment",
    "You've got this",
    "Make today count",
    "Start strong",
    "One step at a time",
    "Keep going",
    "Show up for yourself",
    "Progress over perfection",
    "Believe and act",
    "Do it scared",
    "Small steps, big wins",
    "Stay focused",
    "Trust the process",
    "Choose growth",
    "You are capable",
    "Win the day",
    "Don't quit now",
    "Be consistent",
    "Your effort matters",
    "Forward is forward"
    ]

    def getPhrase(self):
        return random.choice(self.phrase)

    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        self.greeting_Label()
        self.message_Phrase(self.getPhrase())

    def greeting_Label(self):
        label = tk.Label(self, text="Welcome, Pableins!", font=("Segoe UI", 30, "bold"))
        label.pack(pady=40)
    
    def message_Phrase(self, phrase):
        msg_label = tk.Label(self, text=phrase, font=("Segoe UI", 15, "italic"))
        msg_label.pack(pady=10)