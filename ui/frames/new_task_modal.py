import customtkinter as ctk
from ui.widgets.calendary_widget import CalendarioWidget

class newTaskModal(ctk.CTkToplevel):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        self.title("Add New Task")
        self.geometry("600x600")
        self.configure(fg_color="#f0f0f0")
        self.build_modal()
    
    def build_modal(self):
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=0)
        self.grid_rowconfigure(2, weight=0)
        self.grid_rowconfigure(3, weight=0)
        self.grid_rowconfigure(4, weight=0)
        self.grid_rowconfigure(5, weight=0)
        self.grid_rowconfigure(6, weight=0)
        self.grid_columnconfigure(0, weight=1)

        title_label = ctk.CTkLabel(self, text="Add Your New Task", font=("Segoe UI", 18, "bold"))
        title_label.grid(row=0, column=0, pady=10)

        task_name_frame = ctk.CTkFrame(self, fg_color="transparent")
        task_name_frame.grid(row=2, column=0, pady=5, padx=20, sticky='ew')

        task_name_label = ctk.CTkLabel(task_name_frame, text="Task Name:", font=("Segoe UI", 16, "normal"))
        task_name_label.pack(pady=5, padx=20, side='left')
        task_name_entry = ctk.CTkEntry(task_name_frame, width=300, font=("Segoe UI", 16), placeholder_text="Ex: Buy groceries")
        task_name_entry.pack(side='left', pady=5, padx=20)

        category_frame = ctk.CTkFrame(self, fg_color="transparent")
        category_frame.grid(row=3, column=0, pady=5, padx=20, sticky='ew')
        
        category_label = ctk.CTkLabel(category_frame, text="Category:", font=("Segoe UI", 16, "normal"))
        category_label.pack(side='left', pady=5, padx=20)

        category_entry = ctk.CTkEntry(category_frame, width=300, font=("Segoe UI", 16), placeholder_text="Ex: Shopping, Work, Personal")
        category_entry.pack(side='left', pady=5, padx=20)

        priority_date_frame = ctk.CTkFrame(self, fg_color="transparent")
        priority_date_frame.grid(row=4, column=0, pady=10, padx=20, sticky='ew')
        priority_date_frame.grid_columnconfigure(0, weight=1)
        priority_date_frame.grid_columnconfigure(1, weight=1)

        priority_field_frame = ctk.CTkFrame(priority_date_frame, fg_color="transparent")
        priority_field_frame.grid(row=0, column=0, pady=5, padx=5, sticky='ew')
        priority_date_frame.grid_rowconfigure(0, weight=1)
        priority_date_frame.grid_rowconfigure(1, weight=1)


        priority_label = ctk.CTkLabel(priority_field_frame, text="Priority:", font=("Segoe UI", 16, "normal"))
        priority_label.grid(row=0, column=0, pady=5, sticky='w')

        priority_choose = ctk.CTkComboBox(priority_field_frame, width=140, font=("Segoe UI", 16), values=["Low", "Medium", "High"], state="readonly")
        priority_choose.set("Medium")
        priority_choose.grid(row=1, column=0, pady=5, padx=5)

        calendary = CalendarioWidget(priority_date_frame)
        calendary.grid(row=0, column=1, pady=5, padx=5)

        description_frame = ctk.CTkFrame(self, fg_color="#C9C9C9", corner_radius=30)
        description_frame.grid(row=5, column=0, pady=5, padx=20, sticky='ew')
        description_frame.grid_rowconfigure(0, weight=1)
        description_frame.grid_rowconfigure(1, weight=1)
        

        description_label = ctk.CTkLabel(description_frame, text="Description:", font=("Segoe UI", 16, "normal"))
        description_label.grid(row=0, column=0, sticky='w', padx=20)

        description_textbox = ctk.CTkTextbox(description_frame, width=500, height=150, font=("Segoe UI", 16))
        description_textbox.grid(row=1, column=0, pady=30, padx=20)

        add_task_button = ctk.CTkButton(self, text="Add Task", font=("Segoe UI", 16, "bold"),
                                        fg_color="#4CAF50",
                                        hover_color="#45a049",
                                        text_color="white",
                                        cursor="hand2")
        add_task_button.grid(row=6, column=0, pady=20)