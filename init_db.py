import sqlite3, os
from werkzeug.security import generate_password_hash

DB_PATH = 'users.db'

def init():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        name TEXT DEFAULT '',
        active_session INTEGER DEFAULT 0
    )''')

    c.execute('''CREATE TABLE IF NOT EXISTS audit_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        email TEXT NOT NULL,
        action TEXT NOT NULL,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
        description TEXT
    )''')

    c.execute('''CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        worker_email TEXT NOT NULL,
        task_desc TEXT NOT NULL,
        status TEXT DEFAULT 'Pending'
    )''')

    c.execute('''CREATE TABLE IF NOT EXISTS messages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        worker_email TEXT NOT NULL,
        message TEXT NOT NULL,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )''')

    # Add columns if upgrading existing DB
    try: c.execute('ALTER TABLE users ADD COLUMN name TEXT DEFAULT ""')
    except: pass
    try: c.execute('ALTER TABLE users ADD COLUMN active_session INTEGER DEFAULT 0')
    except: pass

    # Seed admin
    c.execute('SELECT COUNT(*) FROM users WHERE email="admin@stratovia.com"')
    if c.fetchone()[0] == 0:
        c.execute('INSERT INTO users (email, password, name) VALUES (?, ?, ?)',
                  ('admin@stratovia.com', generate_password_hash('admin123'), 'Administrator'))
        print("Admin seeded.")

    conn.commit()
    conn.close()
    print("Database initialized.")

if __name__ == '__main__':
    init()
