#!/usr/bin/env python3
"""
Database utility script for managing the tasks database.
Usage:
    python db_utils.py view      - View all tasks
    python db_utils.py reset     - Reset database to default state
    python db_utils.py clear     - Clear all tasks
"""

import sqlite3
import sys
from pathlib import Path

DATABASE = Path(__file__).parent / 'tasks.db'

def view_tasks():
    """Display all tasks in the database"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM tasks ORDER BY id')
    rows = cursor.fetchall()
    
    if not rows:
        print("No tasks found.")
    else:
        print("\n=== Tasks ===")
        print(f"{'ID':<5} {'Title':<30} {'Completed':<10} {'Created':<12}")
        print("-" * 60)
        for row in rows:
            completed = "✓" if row['completed'] else "✗"
            print(f"{row['id']:<5} {row['title']:<30} {completed:<10} {row['created_at']:<12}")
        print(f"\nTotal tasks: {len(rows)}\n")
    
    conn.close()

def reset_database():
    """Reset database to default state"""
    if DATABASE.exists():
        DATABASE.unlink()
        print("Existing database deleted.")
    
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    # Create table
    cursor.execute('''
        CREATE TABLE tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            completed INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL
        )
    ''')
    
    # Insert default tasks
    default_tasks = [
        ("Learn Flask", 1, "2025-10-17"),
        ("Build a web app", 0, "2025-10-17"),
        ("Deploy to production", 0, "2025-10-17")
    ]
    cursor.executemany(
        'INSERT INTO tasks (title, completed, created_at) VALUES (?, ?, ?)',
        default_tasks
    )
    
    conn.commit()
    conn.close()
    
    print("Database reset to default state.")
    view_tasks()

def clear_tasks():
    """Clear all tasks from database"""
    if not DATABASE.exists():
        print("Database does not exist.")
        return
    
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    cursor.execute('DELETE FROM tasks')
    conn.commit()
    
    deleted_count = cursor.rowcount
    conn.close()
    
    print(f"Cleared {deleted_count} tasks from database.")

def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    
    command = sys.argv[1].lower()
    
    if command == 'view':
        view_tasks()
    elif command == 'reset':
        reset_database()
    elif command == 'clear':
        clear_tasks()
    else:
        print(f"Unknown command: {command}")
        print(__doc__)
        sys.exit(1)

if __name__ == '__main__':
    main()
