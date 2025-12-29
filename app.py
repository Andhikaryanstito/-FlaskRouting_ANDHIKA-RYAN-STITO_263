from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

def get_db():
    return sqlite3.connect("database.db")

def init_db():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

@app.route("/", methods=["GET", "POST"])
def index():
    init_db()  

    conn = get_db()
    cursor = conn.cursor()

    if request.method == "POST":
        name = request.form["name"]
        cursor.execute("INSERT INTO user (name) VALUES (?)", (name,))
        conn.commit()

    cursor.execute("SELECT * FROM user")
    users = cursor.fetchall()
    conn.close()

    return render_template("index.html", users=users)

if __name__ == "__main__":
    app.run(debug=True)
