import tkinter as tk
from tkinter import messagebox, ttk
from tkinter import font as tkfont


class Task:
    def __init__(self, title, description, priority):
        self.title = title
        self.description = description
        self.priority = priority
        self.status = "Pending"


class TodoManager:
    def __init__(self, window):
        self.window = window
        self.window.title("🌈 To-Do List Manager")
        self.window.geometry("900x750")
        self.window.configure(bg="#1a1a2e")

        
        self.title_font = tkfont.Font(family="Helvetica", size=16, weight="bold")
        self.label_font = tkfont.Font(family="Helvetica", size=12, weight="bold")
        self.button_font = tkfont.Font(family="Helvetica", size=11, weight="bold")
        self.text_font = tkfont.Font(family="Consolas", size=11)

        self.tasks = []
        self.selected_task_index = None

        self.build_ui()

    def build_ui(self):
        
        header = tk.Frame(self.window, bg="#16213e", height=60)
        header.pack(fill=tk.X, pady=(0, 10))

        tk.Label(
            header,
            text="📋 To-Do List Manager",
            font=("Helvetica", 22, "bold"),
            bg="#16213e",
            fg="#e94560"
        ).pack(pady=10)

        
        main_frame = tk.Frame(self.window, bg="#1a1a2e")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        
        left_panel = tk.Frame(main_frame, bg="#16213e", bd=2, relief=tk.RIDGE)
        left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10), pady=5)

        
        tk.Label(
            left_panel,
            text="✨ Add New Task",
            font=self.title_font,
            bg="#16213e",
            fg="#90aa4c"
        ).pack(pady=(15, 10), padx=15)

        
        tk.Label(left_panel, text="Task Title", font=self.label_font, bg="#16213e", fg="#e94560").pack(anchor=tk.W, padx=15, pady=(10, 2))
        self.title_input = tk.Entry(left_panel, width=35, font=self.text_font, bg="#0f3460", fg="white", insertbackground="white", relief=tk.FLAT)
        self.title_input.pack(padx=15, pady=2, ipady=5)

        
        tk.Label(left_panel, text="Task Description", font=self.label_font, bg="#16213e", fg="#e94560").pack(anchor=tk.W, padx=15, pady=(10, 2))
        self.description_input = tk.Text(left_panel, width=35, height=4, font=self.text_font, bg="#0f3460", fg="white", insertbackground="white", relief=tk.FLAT)
        self.description_input.pack(padx=15, pady=2)

        
        tk.Label(left_panel, text="Task Priority", font=self.label_font, bg="#16213e", fg="#e94560").pack(anchor=tk.W, padx=15, pady=(10, 2))
        
        priority_frame = tk.Frame(left_panel, bg="#16213e")
        priority_frame.pack(padx=15, pady=2)

        self.priority_value = tk.StringVar(value="Medium")
        priorities = [("High", "#e94560"), ("Medium", "#f9c74f"), ("Low", "#90be6d")]
        
        for p, color in priorities:
            rb = tk.Radiobutton(
                priority_frame, 
                text=p, 
                variable=self.priority_value, 
                value=p,
                font=self.label_font,
                bg="#16213e",
                fg=color,
                selectcolor="#a6b2c2",
                activebackground="#16213e",
                activeforeground=color
            )
            rb.pack(side=tk.LEFT, padx=5)

        
        tk.Button(
            left_panel,
            text="➕ ADD TASK",
            font=self.button_font,
            bg="#e94560",
            fg="white",
            activebackground="#c73e54",
            activeforeground="white",
            width=25,
            height=2,
            relief=tk.FLAT,
            cursor="hand2",
            command=self.add_task
        ).pack(pady=20)

        
        tk.Label(
            left_panel,
            text="✏️ Edit Selected Task",
            font=self.title_font,
            bg="#16213e",
            fg="#a73a43"
        ).pack(pady=(10, 5), padx=15)

        tk.Label(left_panel, text="Edit Title", font=self.label_font, bg="#16213e", fg="#f9c74f").pack(anchor=tk.W, padx=15, pady=(5, 2))
        self.edit_title_input = tk.Entry(left_panel, width=35, font=self.text_font, bg="#0f3460", fg="white", insertbackground="white", relief=tk.FLAT)
        self.edit_title_input.pack(padx=15, pady=2, ipady=5)

        tk.Label(left_panel, text="Edit Description", font=self.label_font, bg="#16213e", fg="#f9c74f").pack(anchor=tk.W, padx=15, pady=(5, 2))
        self.edit_desc_input = tk.Text(left_panel, width=35, height=3, font=self.text_font, bg="#0f3460", fg="white", insertbackground="white", relief=tk.FLAT)
        self.edit_desc_input.pack(padx=15, pady=2)

        tk.Label(left_panel, text="Edit Priority", font=self.label_font, bg="#0f3460", fg="#f9c74f").pack(anchor=tk.W, padx=15, pady=(5, 2))

        edit_priority_frame = tk.Frame(left_panel, bg="#16213e")
        edit_priority_frame.pack(padx=15, pady=2)

        self.edit_priority_value = tk.StringVar(value="Medium")
        for p, color in priorities:
            rb = tk.Radiobutton(
                edit_priority_frame, 
                text=p, 
                variable=self.edit_priority_value, 
                value=p,
                font=self.label_font,
                bg="#16213e",
                fg=color,
                selectcolor="#c9d2de",
                activebackground="#16213e",
                activeforeground=color
            )
            rb.pack(side=tk.LEFT, padx=5)

        
        btn_frame = tk.Frame(left_panel, bg="#16213e")
        btn_frame.pack(pady=15)

        tk.Button(
            btn_frame,
            text="💾 SAVE EDIT",
            font=self.button_font,
            bg="#f9c74f",
            fg="#1a1a2e",
            activebackground="#d4a73a",
            width=12,
            height=2,
            relief=tk.FLAT,
            cursor="hand2",
            command=self.save_edit
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            btn_frame,
            text="🗑️ DELETE",
            font=self.button_font,
            bg="#e94560",
            fg="white",
            activebackground="#c73e54",
            width=12,
            height=2,
            relief=tk.FLAT,
            cursor="hand2",
            command=self.delete_task
        ).pack(side=tk.LEFT, padx=5)

        
        right_panel = tk.Frame(main_frame, bg="#16213e", bd=2, relief=tk.RIDGE)
        right_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, pady=5)

        
        list_header = tk.Frame(right_panel, bg="#0f3460", height=40)
        list_header.pack(fill=tk.X)

        tk.Label(
            list_header,
            text="📑 Task List (Click to Select)",
            font=self.title_font,
            bg="#0f3460",
            fg="white"
        ).pack(pady=8)

        
        list_container = tk.Frame(right_panel, bg="#16213e")
        list_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        
        scrollbar = tk.Scrollbar(list_container, bg="#0f3460")
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.task_listbox = tk.Listbox(
            list_container,
            width=50,
            font=self.text_font,
            bg="#0f3460",
            fg="white",
            selectbackground="#e94560",
            selectforeground="white",
            relief=tk.FLAT,
            bd=0,
            highlightthickness=0,
            yscrollcommand=scrollbar.set
        )
        self.task_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.task_listbox.yview)

        
        self.task_listbox.bind('<<ListboxSelect>>', self.on_task_select)

        
        controls_frame = tk.Frame(right_panel, bg="#16213e")
        controls_frame.pack(fill=tk.X, padx=10, pady=10)

       
        tk.Label(controls_frame, text="🔍 Search / Mark Done:", font=self.label_font, bg="#16213e", fg="#e94560").pack(anchor=tk.W, pady=(0, 5))

        self.search_input = tk.Entry(controls_frame, width=40, font=self.text_font, bg="#0f3460", fg="white", insertbackground="white", relief=tk.FLAT)
        self.search_input.pack(pady=2, ipady=5, fill=tk.X)

        btn_row = tk.Frame(controls_frame, bg="#16213e")
        btn_row.pack(pady=10)

        tk.Button(
            btn_row,
            text="✅ Mark Done",
            font=self.button_font,
            bg="#90be6d",
            fg="#1a1a2e",
            activebackground="#7aa85c",
            width=14,
            height=2,
            relief=tk.FLAT,
            cursor="hand2",
            command=self.mark_done
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            btn_row,
            text="🔍 Search",
            font=self.button_font,
            bg="#f9c74f",
            fg="#1a1a2e",
            activebackground="#d4a73a",
            width=14,
            height=2,
            relief=tk.FLAT,
            cursor="hand2",
            command=self.search_task
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            btn_row,
            text="📋 View All",
            font=self.button_font,
            bg="#43aa8b",
            fg="white",
            activebackground="#368f72",
            width=14,
            height=2,
            relief=tk.FLAT,
            cursor="hand2",
            command=self.view_tasks
        ).pack(side=tk.LEFT, padx=5)

       
        self.status_label = tk.Label(
            self.window,
            text="Ready",
            font=("Helvetica", 10),
            bg="#0f3460",
            fg="#90be6d",
            anchor=tk.W
        )
        self.status_label.pack(fill=tk.X, padx=20, pady=(5, 0))

    def get_priority_color(self, priority):
        return {"High": "🔴", "Medium": "🟡", "Low": "🟢"}.get(priority, "⚪")

    def get_status_emoji(self, status):
        return "✅" if status == "Done" else "⏳"

    def sort_tasks(self):
        priority_order = {"High": 1, "Medium": 2, "Low": 3}
        for i in range(len(self.tasks)):
            for j in range(0, len(self.tasks) - i - 1):
                if priority_order[self.tasks[j].priority] > priority_order[self.tasks[j + 1].priority]:
                    self.tasks[j], self.tasks[j + 1] = self.tasks[j + 1], self.tasks[j]

    def add_task(self):
        title = self.title_input.get().strip()
        description = self.description_input.get("1.0", tk.END).strip()
        priority = self.priority_value.get()

        if title == "":
            messagebox.showwarning("Warning", "Please enter task title")
            return

        new_task = Task(title, description, priority)
        self.tasks.append(new_task)
        self.status_label.config(text=f"✅ Task '{title}' added successfully!")
        self.clear_inputs()
        self.view_tasks()

    def view_tasks(self):
        self.task_listbox.delete(0, tk.END)
        self.sort_tasks()

        if len(self.tasks) == 0:
            self.task_listbox.insert(tk.END, "  No tasks available...")
            self.status_label.config(text="No tasks available")
            return

        for idx, task in enumerate(self.tasks):
            emoji = self.get_priority_color(task.priority)
            status = self.get_status_emoji(task.status)
            display = f"  {emoji} [{task.priority}] {status} {task.title}"
            self.task_listbox.insert(tk.END, display)
            
            if task.priority == "High":
                self.task_listbox.itemconfig(idx, {'fg': '#e94560'})
            elif task.priority == "Medium":
                self.task_listbox.itemconfig(idx, {'fg': '#f9c74f'})
            else:
                self.task_listbox.itemconfig(idx, {'fg': '#90be6d'})

        self.status_label.config(text=f"📋 Showing {len(self.tasks)} task(s) | Sorted by Priority")

    def on_task_select(self, event):
        selection = self.task_listbox.curselection()
        if not selection:
            return
        
        idx = selection[0]
        if idx >= len(self.tasks):
            return
            
        self.selected_task_index = idx
        task = self.tasks[idx]

        
        self.edit_title_input.delete(0, tk.END)
        self.edit_title_input.insert(0, task.title)

        self.edit_desc_input.delete("1.0", tk.END)
        self.edit_desc_input.insert("1.0", task.description)

        self.edit_priority_value.set(task.priority)

        self.status_label.config(text=f"✏️ Selected: '{task.title}' — Edit and click Save")

    def save_edit(self):
        if self.selected_task_index is None or self.selected_task_index >= len(self.tasks):
            messagebox.showwarning("Warning", "Please select a task from the list to edit")
            return

        new_title = self.edit_title_input.get().strip()
        new_desc = self.edit_desc_input.get("1.0", tk.END).strip()
        new_priority = self.edit_priority_value.get()

        if new_title == "":
            messagebox.showwarning("Warning", "Task title cannot be empty")
            return

        old_title = self.tasks[self.selected_task_index].title
        self.tasks[self.selected_task_index].title = new_title
        self.tasks[self.selected_task_index].description = new_desc
        self.tasks[self.selected_task_index].priority = new_priority

        self.status_label.config(text=f"💾 Task '{old_title}' updated to '{new_title}'")
        self.view_tasks()

    def delete_task(self):
        if self.selected_task_index is None or self.selected_task_index >= len(self.tasks):
            messagebox.showwarning("Warning", "Please select a task from the list to delete")
            return

        task = self.tasks[self.selected_task_index]
        confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete '{task.title}'?")
        
        if confirm:
            deleted_title = task.title
            self.tasks.pop(self.selected_task_index)
            self.selected_task_index = None
            
           
            self.edit_title_input.delete(0, tk.END)
            self.edit_desc_input.delete("1.0", tk.END)
            
            self.status_label.config(text=f"🗑️ Task '{deleted_title}' deleted")
            self.view_tasks()

    def mark_done(self):
        title = self.search_input.get().strip()

        if title == "":
            messagebox.showwarning("Warning", "Please enter a task title")
            return

        for task in self.tasks:
            if task.title.lower() == title.lower():
                task.status = "Done"
                self.status_label.config(text=f"✅ Task '{task.title}' marked as Done!")
                self.view_tasks()
                return

        messagebox.showwarning("Error", "Task not found")

    def search_task(self):
        keyword = self.search_input.get().strip().lower()

        if keyword == "":
            messagebox.showwarning("Warning", "Please enter a search keyword")
            return

        self.task_listbox.delete(0, tk.END)
        found = False
        count = 0

        for idx, task in enumerate(self.tasks):
            if keyword in task.title.lower() or keyword in task.description.lower():
                emoji = self.get_priority_color(task.priority)
                status = self.get_status_emoji(task.status)
                display = f"  {emoji} [{task.priority}] {status} {task.title}"
                self.task_listbox.insert(tk.END, display)
                
                if task.priority == "High":
                    self.task_listbox.itemconfig(count, {'fg': '#e94560'})
                elif task.priority == "Medium":
                    self.task_listbox.itemconfig(count, {'fg': '#f9c74f'})
                else:
                    self.task_listbox.itemconfig(count, {'fg': '#90be6d'})
                
                found = True
                count += 1

        if not found:
            self.task_listbox.insert(tk.END, "  No matching tasks found...")
            self.status_label.config(text="❌ No matching tasks found")
        else:
            self.status_label.config(text=f"🔍 Found {count} matching task(s)")

    def clear_inputs(self):
        self.title_input.delete(0, tk.END)
        self.description_input.delete("1.0", tk.END)
        self.priority_value.set("Medium")


window = tk.Tk()
app = TodoManager(window)
window.mainloop()
