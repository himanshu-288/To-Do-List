# 📖 To-Do List App - Usage Guide

## 🚀 Getting Started

### Option 1: CLI Version (Command Line)
```bash
python main.py
```

### Option 2: GUI Version (Graphical Interface - Recommended)
```bash
python gui.py
```

---

## 🎯 CLI Version Tutorial

### Starting the App
```
🎉 Welcome to the To-Do List App!
📁 Tasks are saved in 'tasks.json'

================================================================================
📋 TO-DO LIST APPLICATION
================================================================================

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

================================================================================
👉 Enter your choice (0-9):
```

### Example: Adding a Task

```
👉 Enter your choice (0-9): 1

📝 Enter task title: Buy groceries
Priority: 1=Low, 2=Normal (default), 3=High
Enter priority (1-3): 2
✅ Task added! (ID: 1, Priority: normal)
```

### Example: Viewing Tasks

```
👉 Enter your choice (0-9): 2

================================================================================
ID   Status       Priority   Task                            Created        
================================================================================
1    ⏳ Pending   🟡 normal  Buy groceries                  2026-04-15     
2    ✅ Done      🔴 high    Submit report                  2026-04-15     
3    ⏳ Pending   🟢 low     Read documentation             2026-04-15     
================================================================================
```

### Example: Marking Complete

```
👉 Enter your choice (0-9): 5

================================================================================
ID   Status       Priority   Task                            Created        
================================================================================
1    ⏳ Pending   🟡 normal  Buy groceries                  2026-04-15     
================================================================================

Enter task ID to mark complete: 1
✅ Task 1 marked as complete!
```

### Example: Filtering Tasks

```
👉 Enter your choice (0-9): 3  // View pending tasks

================================================================================
ID   Status       Priority   Task                            Created        
================================================================================
3    ⏳ Pending   🟢 low     Read documentation             2026-04-15     
================================================================================
```

### Example: Statistics

```
👉 Enter your choice (0-9): 8

==================================================
📊 TASK STATISTICS
==================================================
Total Tasks:         3
Completed:           1
Pending:             2
Completion Rate:     33.3%
==================================================
```

---

## 🎨 GUI Version Tutorial

### Launch the GUI
```bash
python gui.py
```

You'll see a window like this:

```
┌─────────────────────────────────────────────────────────────────────────────┐
│ 📋 To-Do List Application                   Total: 3 | Completed: 1 | Rate: 33% │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│ [All Tasks] [⏳ Pending] [✅ Completed]              [📝 Edit] [🗑️ Delete] [➕ Add Task] │
│                                                                             │
│ ┌───────────────────────────────────────────────────────────────────────────┐ │
│ │ ID │ Status    │ Priority  │ Task Title              │ Created Date       │ │
│ ├────┼───────────┼───────────┼──────────────────────────┼──────────────────┤ │
│ │ 1  │ ⏳Pending│ 🟡 Normal │ Buy groceries           │ 2026-04-15        │ │
│ │ 2  │ ✅ Done   │ 🔴 High   │ Submit report           │ 2026-04-15        │ │
│ │ 3  │ ⏳Pending│ 🟢 Low    │ Read documentation      │ 2026-04-15        │ │
│ └────┴───────────┴───────────┴──────────────────────────┴──────────────────┘ │
│                                                                             │
│ 💡 Double-click a task to mark as complete/incomplete                     │
└─────────────────────────────────────────────────────────────────────────────┘
```

### GUI Features

#### ➕ Add Task
1. Click the "Add Task" button
2. Enter the task title
3. Select priority level (Low, Normal, High)
4. Click "Save Task"

#### ✅ Mark Complete
- **Double-click** any task to toggle its completion status
- Or select a task and check the Status column

#### 🗑️ Delete Task
1. Click on the task to select it
2. Click the "Delete" button
3. Confirm the deletion

#### 📝 Edit Task
1. Click on the task to select it
2. Click the "Edit" button
3. Modify the title and priority
4. Click "Save Changes"

#### 🔍 Filter Tasks
- **All Tasks**: Show all tasks
- **⏳ Pending**: Show only incomplete tasks
- **✅ Completed**: Show only finished tasks

---

## 🗂️ File Structure Explained

### `tasks.json` - Task Storage
This file stores all your tasks in JSON format:

```json
[
  {
    "id": 1,
    "title": "Buy groceries",
    "completed": false,
    "priority": "normal",
    "created_at": "2026-04-15 10:30:00"
  },
  {
    "id": 2,
    "title": "Submit report",
    "completed": true,
    "priority": "high",
    "created_at": "2026-04-15 09:15:00"
  }
]
```

### Each task contains:
- **id**: Unique identifier (auto-generated)
- **title**: Task description
- **completed**: Boolean (true/false)
- **priority**: "low", "normal", or "high"
- **created_at**: Creation timestamp

---

## 💡 Pro Tips

### Keyboard Shortcuts (CLI)
- Press `1` for quick task addition
- Press `2` to view all tasks
- Press `0` to exit

### Priority System
- 🔴 **High**: Urgent, deadline-based tasks
- 🟡 **Normal**: Regular tasks
- 🟢 **Low**: Optional, nice-to-have tasks

### Organizing Tasks
1. Add all your tasks first
2. Filter by "Pending" to focus on incomplete tasks
3. Use high priority for time-sensitive items
4. Regularly check completion rate

### Backup Your Data
```bash
# On Windows PowerShell
Copy-Item tasks.json tasks.json.backup
```

---

## 🔧 Troubleshooting

### Tasks not saving?
1. Check file permissions in the folder
2. Ensure `tasks.json` file is not read-only
3. Try deleting `tasks.json` and restart (creates fresh file)

### GUI won't open?
- Ensure Tkinter is installed: `python -m tkinter`
- Try the CLI version instead: `python main.py`

### JSON file corrupted?
1. Close the application
2. Backup `tasks.json` if you want to keep it
3. Delete `tasks.json`
4. Restart the application (creates a fresh file)

### Wrong priority showing?
- Valid values are: "low", "normal", "high"
- Default is "normal" if invalid value used

---

## 📊 Example Workflows

### Daily Standup
1. Open the app: `python gui.py`
2. Click "⏳ Pending" to see today's tasks
3. Double-click completed tasks
4. Add new tasks as they come up

### Sprint Planning
1. Add all tasks with high priority
2. Check statistics to see total work
3. Filter by priority to focus
4. Update priorities as work progresses

### Project Management
1. Use different task titles for different projects
2. Use high priority for project-critical items
3. Track completion rate weekly
4. Export stats for reporting

---

## 🎓 Learning Objectives

This app teaches you:

✅ **File I/O** - Reading and writing JSON files  
✅ **Data Structures** - Lists and dictionaries  
✅ **Functions** - Creating reusable code  
✅ **OOP** - Class design and encapsulation  
✅ **UI Design** - CLI and GUI interfaces  
✅ **Error Handling** - Graceful failure management  
✅ **User Experience** - Intuitive interfaces  

---

## 🚀 Next Steps

### Try These Exercises

1. **Add a due date feature**
   - Modify task structure to include `due_date`
   - Sort tasks by due date

2. **Add categories/projects**
   - Group tasks by project
   - Filter by project

3. **Add search functionality**
   - Find tasks by keyword
   - Search by priority

4. **Add recurring tasks**
   - Weekly meetings
   - Monthly reviews

5. **Add database storage**
   - Replace JSON with SQLite
   - Enable multi-user support

---

## 📞 Support

- Check the README.md for detailed documentation
- Review the code comments for learning
- Experiment with adding new features!

**Happy Task Managing! 🎯**
