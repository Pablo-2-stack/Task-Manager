import tkinter as tk
from ui.frames.main_frame import MainFrame

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Task Manager Application")
        self.geometry("1200x600")
        self.main_frame = MainFrame(self)
        self.main_frame.pack(fill='both', expand=True)

if __name__ == "__main__":
    app = App()
    app.mainloop()