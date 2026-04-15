"""
To-Do List Application
A simple CLI-based task manager that stores tasks in JSON format.

Skills demonstrated:
- File handling (JSON)
- List operations and manipulation
- Functions and modular design
- Error handling
"""

# -*- coding: utf-8 -*-
import json
import os
import sys
from datetime import datetime
from pathlib import Path

# Handle Unicode output on Windows
if sys.stdout.encoding != 'utf-8':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')


class TodoApp:
    """A simple to-do list application with file persistence."""
    
    def __init__(self, filename="tasks.json"):
        """Initialize the to-do app with a JSON file for storage."""
        self.filename = filename
        self.tasks = self.load_tasks()
    
    def load_tasks(self):
        """Load tasks from JSON file. Create empty list if file doesn't exist."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as f:
                    return json.load(f)
            except json.JSONDecodeError:
                print("⚠️  Error reading tasks file. Starting fresh.")
                return []
        return []
    
    def save_tasks(self):
        """Save tasks to JSON file with pretty formatting."""
        with open(self.filename, 'w') as f:
            json.dump(self.tasks, f, indent=2)
    
    def add_task(self, title, priority="normal"):
        """
        Add a new task to the list.
        
        Args:
            title (str): Task description
            priority (str): Priority level - "low", "normal", or "high"
        
        Returns:
            dict: The created task
        """
        task = {
            "id": len(self.tasks) + 1,
            "title": title,
            "completed": False,
            "priority": priority,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.tasks.append(task)
        self.save_tasks()
        return task
    
    def delete_task(self, task_id):
        """
        Delete a task by ID.
        
        Args:
            task_id (int): ID of the task to delete
        
        Returns:
            bool: True if deleted, False if not found
        """
        for i, task in enumerate(self.tasks):
            if task["id"] == task_id:
                removed = self.tasks.pop(i)
                self.save_tasks()
                return True
        return False
    
    def mark_complete(self, task_id):
        """
        Mark a task as complete.
        
        Args:
            task_id (int): ID of the task to mark complete
        
        Returns:
            bool: True if marked, False if not found
        """
        for task in self.tasks:
            if task["id"] == task_id:
                task["completed"] = True
                self.save_tasks()
                return True
        return False
    
    def mark_incomplete(self, task_id):
        """
        Mark a task as incomplete (unmark completion).
        
        Args:
            task_id (int): ID of the task to mark incomplete
        
        Returns:
            bool: True if marked, False if not found
        """
        for task in self.tasks:
            if task["id"] == task_id:
                task["completed"] = False
                self.save_tasks()
                return True
        return False
    
    def get_task(self, task_id):
        """
        Get a specific task by ID.
        
        Args:
            task_id (int): ID of the task to retrieve
        
        Returns:
            dict: Task object or None if not found
        """
        for task in self.tasks:
            if task["id"] == task_id:
                return task
        return None
    
    def list_tasks(self, filter_by="all"):
        """
        List all tasks or filter by status.
        
        Args:
            filter_by (str): "all", "completed", or "pending"
        
        Returns:
            list: Filtered list of tasks
        """
        if filter_by == "completed":
            return [t for t in self.tasks if t["completed"]]
        elif filter_by == "pending":
            return [t for t in self.tasks if not t["completed"]]
        return self.tasks
    
    def display_tasks(self, filter_by="all"):
        """Display tasks in a formatted table."""
        tasks = self.list_tasks(filter_by)
        
        if not tasks:
            print(f"\n📭 No {filter_by if filter_by != 'all' else ''} tasks found!\n")
            return
        
        print("\n" + "="*80)
        print(f"{'ID':<4} {'Status':<10} {'Priority':<10} {'Task':<35} {'Created':<15}")
        print("="*80)
        
        for task in tasks:
            status = "✅ Done" if task["completed"] else "⏳ Pending"
            priority_emoji = {"high": "🔴", "normal": "🟡", "low": "🟢"}.get(task["priority"], "🟡")
            task_title = task["title"][:32] + "..." if len(task["title"]) > 32 else task["title"]
            created = task["created_at"][:10]
            
            print(f"{task['id']:<4} {status:<10} {priority_emoji} {task['priority']:<7} {task_title:<35} {created:<15}")
        
        print("="*80 + "\n")
    
    def get_statistics(self):
        """Get summary statistics about tasks."""
        total = len(self.tasks)
        completed = len([t for t in self.tasks if t["completed"]])
        pending = total - completed
        
        return {
            "total": total,
            "completed": completed,
            "pending": pending,
            "completion_rate": (completed / total * 100) if total > 0 else 0
        }


def display_menu():
    """Display the main menu options."""
    print("\n" + "="*80)
    print("📋 TO-DO LIST APPLICATION".center(80))
    print("="*80)
    print("""
    1️⃣  Add new task
    2️⃣  View all tasks
    3️⃣  View pending tasks
    4️⃣  View completed tasks
    5️⃣  Mark task as complete
    6️⃣  Mark task as incomplete
    7️⃣  Delete task
    8️⃣  Show statistics
    9️⃣  Clear all tasks
    0️⃣  Exit
    """)
    print("="*80)


def main():
    """Main CLI interface for the to-do application."""
    app = TodoApp()
    
    print("\n🎉 Welcome to the To-Do List App!")
    print("📁 Tasks are saved in 'tasks.json'\n")
    
    while True:
        display_menu()
        choice = input("👉 Enter your choice (0-9): ").strip()
        
        if choice == "1":
            # Add new task
            title = input("\n📝 Enter task title: ").strip()
            if not title:
                print("❌ Task title cannot be empty!")
                continue
            
            print("Priority: 1=Low, 2=Normal (default), 3=High")
            priority_choice = input("Enter priority (1-3): ").strip()
            priority_map = {"1": "low", "2": "normal", "3": "high"}
            priority = priority_map.get(priority_choice, "normal")
            
            task = app.add_task(title, priority)
            print(f"✅ Task added! (ID: {task['id']}, Priority: {priority})")
        
        elif choice == "2":
            # View all tasks
            app.display_tasks("all")
        
        elif choice == "3":
            # View pending tasks
            app.display_tasks("pending")
        
        elif choice == "4":
            # View completed tasks
            app.display_tasks("completed")
        
        elif choice == "5":
            # Mark task as complete
            app.display_tasks()
            try:
                task_id = int(input("Enter task ID to mark complete: ").strip())
                if app.mark_complete(task_id):
                    print(f"✅ Task {task_id} marked as complete!")
                else:
                    print(f"❌ Task {task_id} not found!")
            except ValueError:
                print("❌ Please enter a valid task ID!")
        
        elif choice == "6":
            # Mark task as incomplete
            app.display_tasks()
            try:
                task_id = int(input("Enter task ID to mark incomplete: ").strip())
                if app.mark_incomplete(task_id):
                    print(f"↩️  Task {task_id} marked as incomplete!")
                else:
                    print(f"❌ Task {task_id} not found!")
            except ValueError:
                print("❌ Please enter a valid task ID!")
        
        elif choice == "7":
            # Delete task
            app.display_tasks()
            try:
                task_id = int(input("Enter task ID to delete: ").strip())
                if app.delete_task(task_id):
                    print(f"🗑️  Task {task_id} deleted!")
                else:
                    print(f"❌ Task {task_id} not found!")
            except ValueError:
                print("❌ Please enter a valid task ID!")
        
        elif choice == "8":
            # Show statistics
            stats = app.get_statistics()
            print("\n" + "="*50)
            print("📊 TASK STATISTICS".center(50))
            print("="*50)
            print(f"Total Tasks:         {stats['total']}")
            print(f"Completed:           {stats['completed']}")
            print(f"Pending:             {stats['pending']}")
            print(f"Completion Rate:     {stats['completion_rate']:.1f}%")
            print("="*50 + "\n")
        
        elif choice == "9":
            # Clear all tasks
            confirm = input("⚠️  Are you sure you want to delete ALL tasks? (yes/no): ").strip().lower()
            if confirm == "yes":
                app.tasks = []
                app.save_tasks()
                print("🗑️  All tasks cleared!")
            else:
                print("✅ Cancelled.")
        
        elif choice == "0":
            # Exit
            print("\n👋 Thank you for using To-Do List App! Goodbye!\n")
            break
        
        else:
            print("❌ Invalid choice! Please enter 0-9.")


if __name__ == "__main__":
    main()
