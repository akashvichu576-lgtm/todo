print("APP FILE IS RUNNING")
from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# Database connection
def get_db():
    conn = sqlite3.connect("todo.db")
    conn.row_factory = sqlite3.Row
    return conn

# Create table
def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

@app.route("/")
def index():
    conn = get_db()
    pending = conn.execute("SELECT * FROM tasks WHERE status='pending'").fetchall()
    progress = conn.execute("SELECT * FROM tasks WHERE status='progress'").fetchall()
    completed = conn.execute("SELECT * FROM tasks WHERE status='completed'").fetchall()
    conn.close()
    return render_template(
        "index.html",
        pending=pending,
        progress=progress,
        completed=completed
    )

@app.route("/add", methods=["POST"])
def add_task():
    title = request.form["title"]
    conn = get_db()
    conn.execute(
        "INSERT INTO tasks (title, status) VALUES (?, ?)",
        (title, "pending")
    )
    conn.commit()
    conn.close()
    return redirect(url_for("index"))

@app.route("/update/<int:task_id>/<string:new_status>")
def update_status(task_id, new_status):
    conn = get_db()
    conn.execute(
        "UPDATE tasks SET status=? WHERE id=?",
        (new_status, task_id)
    )
    conn.commit()
    conn.close()
    return redirect(url_for("index"))

@app.route("/delete/<int:task_id>")
def delete_task(task_id):
    conn = get_db()
    conn.execute("DELETE FROM tasks WHERE id=?", (task_id,))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
