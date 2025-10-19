from flask import Flask, render_template, request, jsonify, g
from datetime import datetime
import os
import sqlite3
from pathlib import Path

app = Flask(__name__)

# Path to the SQLite database file
DATABASE = Path(__file__).parent / 'tasks.db'

def get_db():
    """Get database connection"""
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
        db.row_factory = sqlite3.Row  # This enables column access by name
        # Initialize database if it doesn't exist
        _ensure_db_initialized(db)
    return db

def _ensure_db_initialized(db):
    """Ensure database schema exists"""
    cursor = db.cursor()
    # Check if tasks table exists
    cursor.execute("""
        SELECT name FROM sqlite_master 
        WHERE type='table' AND name='tasks'
    """)
    if cursor.fetchone() is None:
        # Table doesn't exist, create it
        cursor.execute('''
            CREATE TABLE tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                completed INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL
            )
        ''')
        
        # Insert default sample tasks
        default_tasks = [
            ("Learn Flask", 1, "2025-10-17"),
            ("Build a web app", 0, "2025-10-17"),
            ("Deploy to production", 0, "2025-10-17")
        ]
        cursor.executemany(
            'INSERT INTO tasks (title, completed, created_at) VALUES (?, ?, ?)',
            default_tasks
        )
        db.commit()

@app.teardown_appcontext
def close_connection(exception):
    """Close database connection at the end of request"""
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

def init_db():
    """Initialize the database with schema"""
    with app.app_context():
        db = get_db()
        cursor = db.cursor()
        
        # Create tasks table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                completed INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL
            )
        ''')
        
        # Check if table is empty and add default tasks
        cursor.execute('SELECT COUNT(*) FROM tasks')
        count = cursor.fetchone()[0]
        
        if count == 0:
            # Insert default sample tasks
            default_tasks = [
                ("Learn Flask", 1, "2025-10-17"),
                ("Build a web app", 0, "2025-10-17"),
                ("Deploy to production", 0, "2025-10-17")
            ]
            cursor.executemany(
                'INSERT INTO tasks (title, completed, created_at) VALUES (?, ?, ?)',
                default_tasks
            )
        
        db.commit()

def dict_from_row(row):
    """Convert sqlite3.Row to dictionary"""
    return {
        'id': row['id'],
        'title': row['title'],
        'completed': bool(row['completed']),
        'created_at': row['created_at']
    }

@app.route('/')
def index():
    """Home page with task list"""
    db = get_db()
    cursor = db.cursor()
    cursor.execute('SELECT * FROM tasks ORDER BY id')
    rows = cursor.fetchall()
    tasks = [dict_from_row(row) for row in rows]
    return render_template('index.html', tasks=tasks)

@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    """API endpoint to get all tasks"""
    db = get_db()
    cursor = db.cursor()
    cursor.execute('SELECT * FROM tasks ORDER BY id')
    rows = cursor.fetchall()
    tasks = [dict_from_row(row) for row in rows]
    return jsonify(tasks)

@app.route('/api/tasks', methods=['POST'])
def create_task():
    """API endpoint to create a new task"""
    data = request.get_json()
    
    if not data or 'title' not in data:
        return jsonify({'error': 'Title is required'}), 400
    
    db = get_db()
    cursor = db.cursor()
    
    created_at = datetime.now().strftime('%Y-%m-%d')
    cursor.execute(
        'INSERT INTO tasks (title, completed, created_at) VALUES (?, ?, ?)',
        (data['title'], 0, created_at)
    )
    db.commit()
    
    # Get the newly created task
    task_id = cursor.lastrowid
    cursor.execute('SELECT * FROM tasks WHERE id = ?', (task_id,))
    row = cursor.fetchone()
    new_task = dict_from_row(row)
    
    return jsonify(new_task), 201

@app.route('/api/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    """API endpoint to update a task"""
    data = request.get_json()
    
    db = get_db()
    cursor = db.cursor()
    
    # Check if task exists
    cursor.execute('SELECT * FROM tasks WHERE id = ?', (task_id,))
    row = cursor.fetchone()
    
    if not row:
        return jsonify({'error': 'Task not found'}), 404
    
    # Update task fields
    if 'title' in data and 'completed' in data:
        cursor.execute(
            'UPDATE tasks SET title = ?, completed = ? WHERE id = ?',
            (data['title'], int(data['completed']), task_id)
        )
    elif 'title' in data:
        cursor.execute(
            'UPDATE tasks SET title = ? WHERE id = ?',
            (data['title'], task_id)
        )
    elif 'completed' in data:
        cursor.execute(
            'UPDATE tasks SET completed = ? WHERE id = ?',
            (int(data['completed']), task_id)
        )
    
    db.commit()
    
    # Get updated task
    cursor.execute('SELECT * FROM tasks WHERE id = ?', (task_id,))
    row = cursor.fetchone()
    updated_task = dict_from_row(row)
    
    return jsonify(updated_task)

@app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    """API endpoint to delete a task"""
    db = get_db()
    cursor = db.cursor()
    
    # Check if task exists
    cursor.execute('SELECT * FROM tasks WHERE id = ?', (task_id,))
    row = cursor.fetchone()
    
    if not row:
        return jsonify({'error': 'Task not found'}), 404
    
    # Delete task
    cursor.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
    db.commit()
    
    return jsonify({'message': 'Task deleted successfully'})

@app.route('/about')
def about():
    """About page"""
    return render_template('about.html')

@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'version': '1.0.0'
    })

if __name__ == '__main__':
    # Initialize database on startup
    init_db()
    
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_DEBUG', '0') == '1'
    
    app.run(host='0.0.0.0', port=port, debug=debug)