"""
To-Do List Web Server
A Flask-based web application for the to-do list.

Run with: python web_server.py
Then visit: http://localhost:5000
"""

from flask import Flask, render_template, request, jsonify
import json
import os
from datetime import datetime

app = Flask(__name__)
TASKS_FILE = 'tasks.json'


def load_tasks():
    """Load tasks from JSON file."""
    if os.path.exists(TASKS_FILE):
        try:
            with open(TASKS_FILE, 'r') as f:
                return json.load(f)
        except json.JSONDecodeError:
            return []
    return []


def save_tasks(tasks):
    """Save tasks to JSON file."""
    with open(TASKS_FILE, 'w') as f:
        json.dump(tasks, f, indent=2)


@app.route('/')
def index():
    """Serve the main page."""
    return render_template('index.html')


@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    """Get all tasks."""
    tasks = load_tasks()
    return jsonify(tasks)


@app.route('/api/tasks', methods=['POST'])
def add_task():
    """Add a new task."""
    data = request.json
    tasks = load_tasks()
    
    task = {
        'id': int(datetime.now().timestamp() * 1000),
        'title': data.get('title', '').strip(),
        'completed': False,
        'priority': data.get('priority', 'normal'),
        'created_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    if not task['title']:
        return jsonify({'error': 'Task title cannot be empty'}), 400
    
    tasks.append(task)
    save_tasks(tasks)
    return jsonify(task), 201


@app.route('/api/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    """Update a task."""
    data = request.json
    tasks = load_tasks()
    
    for task in tasks:
        if task['id'] == task_id:
            if 'completed' in data:
                task['completed'] = data['completed']
            if 'title' in data:
                task['title'] = data['title']
            if 'priority' in data:
                task['priority'] = data['priority']
            
            save_tasks(tasks)
            return jsonify(task)
    
    return jsonify({'error': 'Task not found'}), 404


@app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    """Delete a task."""
    tasks = load_tasks()
    tasks = [t for t in tasks if t['id'] != task_id]
    save_tasks(tasks)
    return jsonify({'success': True})


@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get task statistics."""
    tasks = load_tasks()
    total = len(tasks)
    completed = len([t for t in tasks if t['completed']])
    pending = total - completed
    rate = (completed / total * 100) if total > 0 else 0
    
    return jsonify({
        'total': total,
        'completed': completed,
        'pending': pending,
        'completion_rate': round(rate, 1)
    })


if __name__ == '__main__':
    print("\n" + "="*60)
    print("🌐 To-Do List Web Server")
    print("="*60)
    print("\n📍 Open your browser and go to:")
    print("   👉 http://localhost:5000")
    print("\n⚠️  Press Ctrl+C to stop the server\n")
    print("="*60 + "\n")
    
    app.run(debug=True, port=5000)
