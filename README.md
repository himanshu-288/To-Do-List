# 📋 To-Do List Application

A feature-rich CLI-based task management application built with Python. This project demonstrates essential programming skills including file handling, list operations, functions, and object-oriented design.

## 🎯 Features

- ✅ **Add Tasks** - Create new tasks with priority levels (low, normal, high)
- ✅ **Delete Tasks** - Remove tasks by ID
- ✅ **Mark Complete** - Toggle task completion status
- ✅ **View Tasks** - Display all tasks, pending only, or completed only
- ✅ **Task Filtering** - Filter by completion status
- ✅ **File Storage** - Persistent storage using JSON format
- ✅ **Statistics** - Track completion rate and task counts
- ✅ **User-Friendly CLI** - Interactive menu with emojis and formatted output

## 🚀 Quick Start

### Prerequisites
- Python 3.6 or higher
- No external dependencies required (uses only Python standard library)

### Running the Application

```bash
python main.py
```

Or:

```powershell
python.exe main.py
```

## 📖 Usage Guide

### Main Menu Options

1. **Add new task** - Create a new task with optional priority level
2. **View all tasks** - Display all tasks in a formatted table
3. **View pending tasks** - Show only incomplete tasks
4. **View completed tasks** - Show only finished tasks
5. **Mark task as complete** - Check off a task as done
6. **Mark task as incomplete** - Uncheck a completed task
7. **Delete task** - Remove a task permanently
8. **Show statistics** - View task completion metrics
9. **Clear all tasks** - Delete all tasks at once
0. **Exit** - Quit the application

### Example Workflow

```
1. Select option 1 to add a task
2. Enter task title: "Buy groceries"
3. Select priority: 2 (normal)
4. Select option 2 to view all tasks
5. Select option 5 to mark the task complete
6. Select option 8 to see your progress
```

## 📁 File Structure

```
To do List/
├── main.py          # Main application file
├── tasks.json       # Task storage (auto-created)
└── README.md        # This file
```

## 📝 Task Data Structure

Tasks are stored in `tasks.json` in the following format:

```json
[
  {
    "id": 1,
    "title": "Buy groceries",
    "completed": false,
    "priority": "normal",
    "created_at": "2026-04-15 10:30:45"
  }
]
```

## 🎓 Skills Demonstrated

### 1. **File Handling**
- Reading from and writing to JSON files
- Error handling for file operations
- Persistent data storage

### 2. **Lists & Data Structures**
- Storing and manipulating task lists
- Filtering and sorting operations
- Working with dictionaries in lists

### 3. **Functions**
- Modular function design
- Docstrings and type hints
- Separation of concerns
- Return values and error handling

### 4. **Object-Oriented Programming**
- Class design and encapsulation
- Constructor and instance methods
- Data persistence within objects

### 5. **User Interface**
- Interactive CLI menu
- Input validation
- Formatted output with emojis
- Error handling and user feedback

## 🔧 Code Highlights

### Class-Based Architecture
The `TodoApp` class encapsulates all task management logic:

```python
class TodoApp:
    def add_task(self, title, priority="normal"):
        # Task creation logic
        
    def delete_task(self, task_id):
        # Task deletion logic
        
    def mark_complete(self, task_id):
        # Completion toggling
```

### File Persistence
Automatic loading and saving of tasks:

```python
def load_tasks(self):
    # Load from JSON file
    
def save_tasks(self):
    # Save to JSON file
```

### Data Filtering
Multiple filtering options:

```python
def list_tasks(self, filter_by="all"):
    # Filter by completion status
```

## 🚀 Future Enhancements

### Planned Features

1. **GUI with Tkinter**
   - Graphical interface replacing CLI
   - Click buttons to manage tasks
   - Progress bar for completion rate

2. **Advanced Features**
   - Task due dates and reminders
   - Task categories/projects
   - Task notes and descriptions
   - Recurring tasks
   - Search functionality

3. **Data Features**
   - Database storage (SQLite)
   - Export/import tasks (CSV, Excel)
   - Cloud synchronization

4. **UI Improvements**
   - Color-coded priorities
   - Sort options
   - Task history and undo

## 📊 Sample Output

```
================================================================================
ID   Status       Priority   Task                            Created        
================================================================================
1    ✅ Done      🟡 normal  Buy groceries                  2026-04-15     
2    ⏳ Pending   🔴 high    Finish project report          2026-04-15     
3    ⏳ Pending   🟢 low     Read documentation             2026-04-15     
================================================================================

==================================================
📊 TASK STATISTICS
==================================================
Total Tasks:         3
Completed:           1
Pending:             2
Completion Rate:     33.3%
==================================================
```

## 💡 Tips & Tricks

- **Quick Reference**: Menu options are numbered 0-9 for easy selection
- **Priority Levels**: Use "high" for urgent tasks, "low" for optional tasks
- **Data Safety**: All changes are automatically saved to `tasks.json`
- **Fresh Start**: Delete `tasks.json` to start with a clean slate
- **Backup**: Copy `tasks.json` to create a backup of your tasks

## 🤝 Learning Path

This project is designed to build Python skills progressively:

### Beginner Topics
- Basic input/output (print, input)
- Lists and dictionaries
- Loops and conditionals
- Functions

### Intermediate Topics
- File I/O operations
- JSON handling
- Error handling (try/except)
- List comprehensions

### Advanced Topics
- Object-oriented programming
- Class methods and properties
- Encapsulation and abstraction
- Data persistence

## ❓ Troubleshooting

**Q: The program won't start**
- Ensure Python is installed: `python --version`
- Check the file path and filename

**Q: Tasks aren't being saved**
- Check write permissions in the folder
- Ensure `tasks.json` isn't corrupted
- Delete `tasks.json` and restart to reset

**Q: JSON file looks corrupted**
- Close the application
- Delete `tasks.json` (backup if needed)
- Restart the application to create a fresh file

## 📜 License

This project is free to use for educational purposes.

## 🎓 Credits

Created as a learning project to demonstrate Python fundamentals including file handling, lists, functions, and OOP concepts.

---

**Happy Task Managing! 🎯**
