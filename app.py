from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# --------------------------
# DATABASE FUNCTIONS
# --------------------------

def get_db_connection():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cur = conn.cursor()

    # Employees Table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            role TEXT
        )
    """)

    # Tasks Table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            description TEXT,
            assigned_to TEXT,
            status TEXT
        )
    """)

    # Insert sample employees if empty
    cur.execute("SELECT COUNT(*) FROM employees")
    if cur.fetchone()[0] == 0:
        cur.execute("INSERT INTO employees (name, role) VALUES ('Raj', 'Manager')")
        cur.execute("INSERT INTO employees (name, role) VALUES ('Aisha', 'Employee')")
        cur.execute("INSERT INTO employees (name, role) VALUES ('Rohit', 'Employee')")

    conn.commit()
    conn.close()


# --------------------------
# ROUTES
# --------------------------

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/tasks")
def tasks():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM tasks")
    task_list = cur.fetchall()
    conn.close()
    return render_template("tasks.html", tasks=task_list)


@app.route("/assign", methods=["GET", "POST"])
def assign():
    conn = get_db_connection()
    cur = conn.cursor()

    # Get employees list
    cur.execute("SELECT name FROM employees")
    employees = cur.fetchall()

    if request.method == "POST":
        title = request.form["title"]
        description = request.form["description"]
        assigned_to = request.form["assigned_to"]

        cur.execute(
            "INSERT INTO tasks (title, description, assigned_to, status) VALUES (?, ?, ?, ?)",
            (title, description, assigned_to, "Pending")
        )

        conn.commit()
        conn.close()
        return redirect("/tasks")

    conn.close()
    return render_template("assign.html", employees=employees)


# --------------------------
# RUN SERVER
# --------------------------

if __name__ == "__main__":
    init_db()            # Create DB if not exists
    app.run(debug=True)  # Start server
