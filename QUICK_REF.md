# ⚡ Quick Reference Guide

## 🚀 Quick Start

```bash
# CLI Version (Command Line)
python main.py

# GUI Version (Graphical Interface)
python gui.py
```

---

## 📋 CLI Menu Reference

| Option | Action |
|--------|--------|
| 1️⃣ | Add new task |
| 2️⃣ | View all tasks |
| 3️⃣ | View pending tasks |
| 4️⃣ | View completed tasks |
| 5️⃣ | Mark task as complete |
| 6️⃣ | Mark task as incomplete |
| 7️⃣ | Delete task |
| 8️⃣ | Show statistics |
| 9️⃣ | Clear all tasks |
| 0️⃣ | Exit |

---

## 🎨 GUI Controls

| Action | How |
|--------|-----|
| **Add Task** | Click "➕ Add Task" button |
| **Mark Complete** | Double-click task in list |
| **Delete Task** | Select task → Click "🗑️ Delete" |
| **Edit Task** | Select task → Click "📝 Edit" |
| **Filter Pending** | Click "⏳ Pending" button |
| **Filter Completed** | Click "✅ Completed" button |
| **View All** | Click "All Tasks" button |

---

## 🎯 Priority Levels

| Priority | Symbol | Use Case |
|----------|--------|----------|
| High | 🔴 | Urgent, deadline-based |
| Normal | 🟡 | Regular tasks |
| Low | 🟢 | Optional, nice-to-have |

---

## 📊 Task Status Icons

| Icon | Status | Meaning |
|------|--------|---------|
| ⏳ | Pending | Not yet completed |
| ✅ | Done | Completed |

---

## 🗂️ File Structure

```
To do List/
├── main.py           # CLI version
├── gui.py            # GUI version  
├── tasks.json        # Your task data
├── README.md         # Full documentation
├── USAGE_GUIDE.md    # Detailed tutorials
└── QUICK_REF.md      # This file!
```

---

## 📝 Task Data Format (tasks.json)

```json
{
  "id": 1,
  "title": "Task description",
  "completed": false,
  "priority": "normal",  // "low", "normal", or "high"
  "created_at": "2026-04-15 10:30:00"
}
```

---

## 💻 Python Requirements

- Python 3.6 or higher
- No external packages required (uses only standard library)
- Tkinter (usually pre-installed with Python)

---

## 🔄 Common Workflows

### Add & Complete a Task (CLI)
```
1. Press 1 (Add task)
2. Enter task title
3. Choose priority
4. Press 5 (Mark complete)
5. Enter task ID
```

### Add & Complete a Task (GUI)
```
1. Click "➕ Add Task"
2. Enter title and priority
3. Click "Save Task"
4. Double-click task to mark complete
```

### View Progress
```
CLI:  Press 8 (Statistics)
GUI:  Look at top-right corner for stats
```

### Filter by Status (GUI)
```
⏳ Pending  →  Shows incomplete tasks
✅ Completed →  Shows finished tasks
All Tasks  →  Shows everything
```

---

## 🛠️ Troubleshooting

| Problem | Solution |
|---------|----------|
| "Python not found" | Install Python from python.org |
| "Module not found" | Tasks.json might be corrupted; delete and restart |
| GUI won't open | Try CLI version; check Tkinter: `python -m tkinter` |
| Tasks not saving | Check file permissions in folder |

---

## 📚 Key Functions (Developers)

### CLI Version (main.py)

```python
app = TodoApp()                    # Create app instance
app.add_task(title, priority)     # Add task
app.delete_task(task_id)          # Delete task
app.mark_complete(task_id)        # Mark as done
app.mark_incomplete(task_id)      # Mark as pending
app.list_tasks(filter_by)         # Get filtered tasks
app.get_statistics()              # Get stats dict
```

### GUI Version (gui.py)

```python
app = TodoAppGUI(root)            # Create GUI instance
app.load_tasks()                  # Load from JSON
app.save_tasks()                  # Save to JSON
app.refresh_task_list()           # Update display
app.set_filter(filter_type)       # Apply filter
```

---

## 🎓 Skills Covered

- ✅ File Handling (JSON reading/writing)
- ✅ Data Structures (Lists, Dictionaries)
- ✅ Functions (Modular design)
- ✅ Object-Oriented Programming (Classes)
- ✅ Error Handling (Try/Except)
- ✅ UI Design (CLI and Tkinter)
- ✅ Data Persistence (Save/Load)

---

## 🚀 Upgrade Ideas

1. **Add due dates** - Sort by deadline
2. **Add categories** - Organize by project
3. **Add notes** - Additional task details
4. **Add search** - Find tasks by keyword
5. **Add database** - Use SQLite instead of JSON
6. **Add cloud sync** - Save to the cloud
7. **Add notifications** - Remind about deadlines

---

## 📊 Statistics Explained

```
Total Tasks:     3          # All tasks ever created
Completed:       1          # Tasks marked as complete
Pending:         2          # Tasks still to do
Completion Rate: 33.3%      # Percentage completed
```

---

## 🔐 Data Backup

```bash
# Windows PowerShell
Copy-Item tasks.json tasks.json.backup
```

---

## 💡 Tips & Tricks

- Use **high priority** for time-sensitive tasks
- **Filter by pending** to focus on what's left
- **Double-click** in GUI to quickly mark complete
- **Statistics** help track your productivity
- **Regular backups** protect your data

---

## 📞 Quick Help

Need more details? Check these files:
- **README.md** - Full documentation
- **USAGE_GUIDE.md** - Detailed tutorials
- **main.py** - Source code with comments
- **gui.py** - GUI source code

---

## ⌨️ CLI Keyboard Tips

- **Ctrl+C** - Force quit (not recommended)
- **Enter** - Confirm choices
- **0** - Always returns to menu

---

## 🎯 Goal Tracking

Set a goal and track your progress:

```
Weekly Goal: 10 tasks
Monday:  Added 3 tasks
Tuesday: Added 2 tasks, Completed 2
Wednesday: Completed 3 more
Status: 50% complete (5/10)
```

---

**Last Updated:** April 2026  
**Version:** 1.0 (CLI + GUI)  
**Status:** Ready to Use ✅

Happy Task Managing! 🎯
