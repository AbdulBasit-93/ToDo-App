import os
import sqlite3
from flask import Flask, request, redirect, url_for, render_template

app = Flask(__name__)
DB_PATH = os.getenv("DB_PATH", "tasks.db")


def get_db():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con


def init_db():
    con = get_db()
    con.execute(
        "CREATE TABLE IF NOT EXISTS tasks ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "title TEXT NOT NULL, "
        "done INTEGER NOT NULL DEFAULT 0)"
    )
    con.commit()
    con.close()


@app.route("/")
def index():
    con = get_db()
    tasks = con.execute("SELECT * FROM tasks ORDER BY done, id DESC").fetchall()
    con.close()
    pending = sum(1 for t in tasks if not t["done"])
    return render_template("index.html", tasks=tasks, pending=pending)


@app.route("/add", methods=["POST"])
def add():
    title = request.form.get("title", "").strip()
    if title:
        con = get_db()
        con.execute("INSERT INTO tasks (title) VALUES (?)", (title,))
        con.commit()
        con.close()
    return redirect(url_for("index"))


@app.route("/toggle/<int:task_id>", methods=["POST"])
def toggle(task_id):
    con = get_db()
    con.execute("UPDATE tasks SET done = 1 - done WHERE id = ?", (task_id,))
    con.commit()
    con.close()
    return redirect(url_for("index"))


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete(task_id):
    con = get_db()
    con.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    con.commit()
    con.close()
    return redirect(url_for("index"))


@app.route("/health")
def health():
    return {"status": "ok"}


init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
