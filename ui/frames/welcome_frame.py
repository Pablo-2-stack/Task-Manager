import tkinter as tk
import random
from tkinter import ttk
import customtkinter as ctk
from PIL import Image, ImageTk
import os

class WelcomeFrame(tk.Frame):

    phrase = ["🔥 Today is your moment",
    "🚀 You've got this",
    "🔥 Make today count",
    "💡Start strong",
    "📌 One step at a time",
    "🎯 Keep going",
    "💪 Show up for yourself",
    "💎 Progress over perfection",
    "🧱 Believe and act",
    "📝 Do it scared",
    "📈 Small steps, big wins",
    "🏋️ Stay focused",
    "🌈 Trust the process",
    "🔝 Choose growth",
    "💡 You are capable",
    "🏆 Win the day",
    "⚡ Don't quit now",
    "✅ Be consistent",
    "🔋 Your effort matters",
    "✨ Forward is forward"
    ]
    def getPhrase(self):
        return random.choice(self.phrase)

    def __init__(self, parent, **kwargs):
        super().__init__(parent, bg="#D6D4D4", **kwargs)
        self.bg_image = None
        self.load_background_image()
        self.greeting_Label()
        self.message_Phrase(self.getPhrase())

    def load_background_image(self):
    
        try:
            image_path = os.path.join(os.path.dirname(__file__), "..", "images", "welcome_frame.png")
            
            original_image = Image.open(image_path)
            
            self.bg_image = ImageTk.PhotoImage(original_image)
            
            bg_label = tk.Label(self, image=self.bg_image)
            bg_label.image = self.bg_image
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)
            bg_label.lower()
           
        except Exception as e:
            print(f"Error loading background image: {e}")

    def greeting_Label(self):
        label = tk.Label(self, text="Welcome, Pableins!", font=("Segoe UI", 31, "bold"), fg="#333333", bg="#FBDEFA")
        label.pack(pady=30)
        label.lift()
    
    def message_Phrase(self, phrase):
        msg_label = tk.Label(self, text=phrase, font=("Segoe UI", 23, "normal"), fg="#333333", bg="#FAE3F8")
        msg_label.pack(pady=20)
        msg_label.lift()