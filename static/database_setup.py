import sqlite3

# Create a new database
conn = sqlite3.connect("database.db")
cur = conn.cursor()

# Employees table
cur.execute("""
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    role TEXT
)
""")

# Tasks table
cur.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    description TEXT,
    assigned_to TEXT,
    status TEXT
)
""")

# Add sample employees
cur.execute("INSERT INTO employees (name, role) VALUES ('Raj', 'manager')")
cur.execute("INSERT INTO employees (name, role) VALUES ('Aisha', 'employee')")
cur.execute("INSERT INTO employees (name, role) VALUES ('Rohit', 'employee')")

conn.commit()
conn.close()

print("Database created successfully!")
