"""
To-Do List Application - GUI Version (Tkinter)
A graphical interface for the to-do list application.

This is the upgrade path from the CLI version.
Run this file instead of main.py to use the GUI.
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import json
import os
from datetime import datetime


class TodoAppGUI:
    """GUI version of the To-Do List application using Tkinter."""
    
    def __init__(self, root):
        """Initialize the GUI application."""
        self.root = root
        self.root.title("📋 To-Do List Application")
        self.root.geometry("900x600")
        self.root.resizable(True, True)
        
        self.filename = "tasks.json"
        self.tasks = self.load_tasks()
        self.current_filter = "all"
        
        # Configure style
        self.root.configure(bg="#f0f0f0")
        style = ttk.Style()
        style.theme_use('clam')
        
        self.setup_ui()
        self.refresh_task_list()
    
    def load_tasks(self):
        """Load tasks from JSON file."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as f:
                    return json.load(f)
            except json.JSONDecodeError:
                messagebox.showerror("Error", "Error reading tasks file!")
                return []
        return []
    
    def save_tasks(self):
        """Save tasks to JSON file."""
        with open(self.filename, 'w') as f:
            json.dump(self.tasks, f, indent=2)
    
    def setup_ui(self):
        """Set up the user interface."""
        # Top frame with title and stats
        top_frame = ttk.Frame(self.root, padding="10")
        top_frame.pack(fill="x")
        
        title_label = ttk.Label(top_frame, text="📋 To-Do List Manager", 
                                font=("Arial", 18, "bold"))
        title_label.pack(side="left")
        
        # Statistics
        self.stats_label = ttk.Label(top_frame, text="", font=("Arial", 10))
        self.stats_label.pack(side="right")
        
        # Filter and action frame
        action_frame = ttk.Frame(self.root, padding="10")
        action_frame.pack(fill="x")
        
        # Filter buttons
        ttk.Label(action_frame, text="Filter:").pack(side="left", padx=5)
        
        ttk.Button(action_frame, text="All Tasks", 
                   command=lambda: self.set_filter("all")).pack(side="left", padx=2)
        ttk.Button(action_frame, text="⏳ Pending", 
                   command=lambda: self.set_filter("pending")).pack(side="left", padx=2)
        ttk.Button(action_frame, text="✅ Completed", 
                   command=lambda: self.set_filter("completed")).pack(side="left", padx=2)
        
        # Action buttons
        ttk.Button(action_frame, text="➕ Add Task", 
                   command=self.add_task_dialog).pack(side="right", padx=5)
        ttk.Button(action_frame, text="🗑️ Delete", 
                   command=self.delete_selected_task).pack(side="right", padx=2)
        ttk.Button(action_frame, text="📝 Edit", 
                   command=self.edit_selected_task).pack(side="right", padx=2)
        
        # Treeview for tasks
        tree_frame = ttk.Frame(self.root)
        tree_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Scrollbars
        vsb = ttk.Scrollbar(tree_frame, orient="vertical")
        vsb.pack(side="right", fill="y")
        
        hsb = ttk.Scrollbar(tree_frame, orient="horizontal")
        hsb.pack(side="bottom", fill="x")
        
        # Create Treeview
        self.tree = ttk.Treeview(tree_frame, columns=("Status", "Priority", "Title", "Created"),
                                  show="tree headings", yscrollcommand=vsb.set,
                                  xscrollcommand=hsb.set, height=15)
        
        vsb.config(command=self.tree.yview)
        hsb.config(command=self.tree.xview)
        
        # Define columns
        self.tree.column("#0", width=40, anchor="center")
        self.tree.column("Status", width=80, anchor="center")
        self.tree.column("Priority", width=80, anchor="center")
        self.tree.column("Title", width=400, anchor="w")
        self.tree.column("Created", width=120, anchor="center")
        
        # Define headings
        self.tree.heading("#0", text="ID")
        self.tree.heading("Status", text="Status")
        self.tree.heading("Priority", text="Priority")
        self.tree.heading("Title", text="Task Title")
        self.tree.heading("Created", text="Created Date")
        
        # Bind double-click to mark complete
        self.tree.bind("<Double-1>", self.toggle_task_complete)
        
        self.tree.pack(fill="both", expand=True)
        
        # Bottom frame with info
        bottom_frame = ttk.Frame(self.root, padding="10")
        bottom_frame.pack(fill="x")
        
        ttk.Label(bottom_frame, text="💡 Double-click a task to mark as complete/incomplete",
                  font=("Arial", 9), foreground="gray").pack(side="left")
    
    def set_filter(self, filter_type):
        """Set the filter and refresh the task list."""
        self.current_filter = filter_type
        self.refresh_task_list()
    
    def get_filtered_tasks(self):
        """Get tasks based on current filter."""
        if self.current_filter == "completed":
            return [t for t in self.tasks if t["completed"]]
        elif self.current_filter == "pending":
            return [t for t in self.tasks if not t["completed"]]
        return self.tasks
    
    def refresh_task_list(self):
        """Refresh the task list display."""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Get filtered tasks
        filtered_tasks = self.get_filtered_tasks()
        
        # Add tasks to tree
        for task in filtered_tasks:
            status = "✅ Done" if task["completed"] else "⏳ Pending"
            priority_emoji = {"high": "🔴", "normal": "🟡", "low": "🟢"}.get(task["priority"], "🟡")
            priority_text = f"{priority_emoji} {task['priority'].upper()}"
            
            tag = "completed" if task["completed"] else "pending"
            
            self.tree.insert("", "end", text=str(task["id"]),
                           values=(status, priority_text, task["title"], task["created_at"][:10]),
                           tags=(tag,))
        
        # Configure tags for styling
        self.tree.tag_configure("completed", foreground="gray")
        self.tree.tag_configure("pending", foreground="black")
        
        # Update statistics
        self.update_statistics()
    
    def update_statistics(self):
        """Update the statistics display."""
        total = len(self.tasks)
        completed = len([t for t in self.tasks if t["completed"]])
        pending = total - completed
        completion_rate = (completed / total * 100) if total > 0 else 0
        
        stats_text = f"Total: {total} | Completed: {completed} | Pending: {pending} | Rate: {completion_rate:.0f}%"
        self.stats_label.config(text=stats_text)
    
    def add_task_dialog(self):
        """Show dialog to add a new task."""
        dialog = tk.Toplevel(self.root)
        dialog.title("Add New Task")
        dialog.geometry("400x200")
        dialog.resizable(False, False)
        
        # Center the dialog
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Title
        ttk.Label(dialog, text="Task Title:", font=("Arial", 10)).pack(anchor="w", padx=20, pady=(20, 5))
        
        title_entry = ttk.Entry(dialog, width=40)
        title_entry.pack(padx=20, pady=5)
        title_entry.focus()
        
        # Priority
        ttk.Label(dialog, text="Priority:", font=("Arial", 10)).pack(anchor="w", padx=20, pady=(10, 5))
        
        priority_frame = ttk.Frame(dialog)
        priority_frame.pack(padx=20, pady=5)
        
        priority_var = tk.StringVar(value="normal")
        ttk.Radiobutton(priority_frame, text="🟢 Low", value="low", 
                       variable=priority_var).pack(side="left", padx=10)
        ttk.Radiobutton(priority_frame, text="🟡 Normal", value="normal", 
                       variable=priority_var).pack(side="left", padx=10)
        ttk.Radiobutton(priority_frame, text="🔴 High", value="high", 
                       variable=priority_var).pack(side="left", padx=10)
        
        # Buttons
        def save_task():
            title = title_entry.get().strip()
            if not title:
                messagebox.showwarning("Warning", "Please enter a task title!")
                return
            
            task = {
                "id": len(self.tasks) + 1,
                "title": title,
                "completed": False,
                "priority": priority_var.get(),
                "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            self.tasks.append(task)
            self.save_tasks()
            self.refresh_task_list()
            dialog.destroy()
            messagebox.showinfo("Success", "Task added successfully!")
        
        button_frame = ttk.Frame(dialog)
        button_frame.pack(pady=20)
        
        ttk.Button(button_frame, text="Save Task", command=save_task).pack(side="left", padx=5)
        ttk.Button(button_frame, text="Cancel", command=dialog.destroy).pack(side="left", padx=5)
    
    def toggle_task_complete(self, event):
        """Toggle task completion status on double-click."""
        selection = self.tree.selection()
        if not selection:
            return
        
        item_id = selection[0]
        task_id = int(self.tree.item(item_id)["text"])
        
        for task in self.tasks:
            if task["id"] == task_id:
                task["completed"] = not task["completed"]
                self.save_tasks()
                self.refresh_task_list()
                status = "marked as complete" if task["completed"] else "marked as incomplete"
                messagebox.showinfo("Success", f"Task {status}!")
                break
    
    def delete_selected_task(self):
        """Delete the selected task."""
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a task to delete!")
            return
        
        item_id = selection[0]
        task_id = int(self.tree.item(item_id)["text"])
        
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this task?"):
            self.tasks = [t for t in self.tasks if t["id"] != task_id]
            self.save_tasks()
            self.refresh_task_list()
            messagebox.showinfo("Success", "Task deleted!")
    
    def edit_selected_task(self):
        """Edit the selected task."""
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a task to edit!")
            return
        
        item_id = selection[0]
        task_id = int(self.tree.item(item_id)["text"])
        
        task = None
        for t in self.tasks:
            if t["id"] == task_id:
                task = t
                break
        
        if not task:
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title("Edit Task")
        dialog.geometry("400x200")
        dialog.resizable(False, False)
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Title
        ttk.Label(dialog, text="Task Title:", font=("Arial", 10)).pack(anchor="w", padx=20, pady=(20, 5))
        
        title_entry = ttk.Entry(dialog, width=40)
        title_entry.insert(0, task["title"])
        title_entry.pack(padx=20, pady=5)
        title_entry.focus()
        title_entry.select_range(0, tk.END)
        
        # Priority
        ttk.Label(dialog, text="Priority:", font=("Arial", 10)).pack(anchor="w", padx=20, pady=(10, 5))
        
        priority_frame = ttk.Frame(dialog)
        priority_frame.pack(padx=20, pady=5)
        
        priority_var = tk.StringVar(value=task["priority"])
        ttk.Radiobutton(priority_frame, text="🟢 Low", value="low", 
                       variable=priority_var).pack(side="left", padx=10)
        ttk.Radiobutton(priority_frame, text="🟡 Normal", value="normal", 
                       variable=priority_var).pack(side="left", padx=10)
        ttk.Radiobutton(priority_frame, text="🔴 High", value="high", 
                       variable=priority_var).pack(side="left", padx=10)
        
        # Buttons
        def save_changes():
            new_title = title_entry.get().strip()
            if not new_title:
                messagebox.showwarning("Warning", "Please enter a task title!")
                return
            
            task["title"] = new_title
            task["priority"] = priority_var.get()
            self.save_tasks()
            self.refresh_task_list()
            dialog.destroy()
            messagebox.showinfo("Success", "Task updated successfully!")
        
        button_frame = ttk.Frame(dialog)
        button_frame.pack(pady=20)
        
        ttk.Button(button_frame, text="Save Changes", command=save_changes).pack(side="left", padx=5)
        ttk.Button(button_frame, text="Cancel", command=dialog.destroy).pack(side="left", padx=5)


def main():
    """Launch the GUI application."""
    root = tk.Tk()
    app = TodoAppGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
