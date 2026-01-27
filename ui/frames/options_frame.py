import customtkinter as ctk
from ui.frames.new_task_modal import newTaskModal
from ui.widgets.calendary_widget import CalendarioWidget 


#Frame for displaying options and calendar

class options_Frame(ctk.CTkFrame):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, fg_color="transparent", **kwargs)
        self.build_options_frame()
    
    def build_options_frame(self):
        
        #Configure general grid
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=0)
        self.grid_rowconfigure(2, weight=0)

        #Add new task frame
        self.add_new_task_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.add_new_task_frame.grid(row=0, column=0, pady=10, sticky='ew')

        add_task_button = ctk.CTkButton(self.add_new_task_frame, text="➕ Add Task", fg_color="#4CAF50",
                                   hover_color="#45a049",
                                   text_color="white", font=("Segoe UI", 17, "bold"), cursor="hand2"
                                   ,command=lambda: newTaskModal(self).show())
        add_task_button.pack(pady=10, padx=10, side='left')


        #Calendar frame
        self.calendary_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.calendary_frame.grid(row=1, column=0, pady=0, sticky='ew')
        
        # Calendar widget in calendar frame
        calendar = CalendarioWidget(self.calendary_frame)
        calendar.pack(fill='both', expand=True)

        #Options frame
        self.options_frame = ctk.CTkFrame(self, fg_color="#E0E0E0", corner_radius=10)
        self.options_frame.grid_columnconfigure(0, weight=1)
        self.options_frame.grid_rowconfigure(0, weight=1)
        self.options_frame.grid_rowconfigure(1, weight=1)
        self.options_frame.grid(row=2, column=0, pady=50, sticky='ew')
        
        # Buttons and Label in options frame

        description_title_label = ctk.CTkLabel(self.options_frame, text="Task Description", 
                                         font=("Segoe UI", 17, "bold"))
        description_title_label.grid(row=0, column=0, pady=5, sticky='ew', padx=20)

        edit_button = ctk.CTkButton(self.options_frame, text="✏️ Edit task", 
                                   font=("Segoe UI", 15, "bold"),
                                   fg_color="#2196F3",
                                   hover_color="#1976D2",
                                   text_color="white",
                                   cursor="hand2")
        edit_button.grid(row=0, column=1, pady=5, sticky='ew', padx=20)
        delete_button = ctk.CTkButton(self.options_frame, text="🗑️ Delete task",
                                   font=("Segoe UI", 15, "bold"),
                                   fg_color="#f44336",
                                   hover_color="#D32F2F",
                                   text_color="white",
                                   cursor="hand2")
        delete_button.grid(row=0, column=2, pady=10, sticky='ew', padx=20)

        description_task_label = ctk.CTkLabel(self.options_frame, text="No task selected", 
                                         font=("Segoe UI", 17, "normal"))
        description_task_label.grid(row=1, column=0, pady=5, sticky='ew', padx=20)