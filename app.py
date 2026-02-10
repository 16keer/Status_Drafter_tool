from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

# Database connection
def get_db_connection():
    conn = sqlite3.connect("status.db")
    conn.row_factory = sqlite3.Row
    return conn

# Create table
conn = get_db_connection()
conn.execute("""
CREATE TABLE IF NOT EXISTS status_updates (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    completed TEXT,
    planned TEXT,
    blockers TEXT
)
""")
conn.commit()
conn.close()


@app.route("/")
def home():
    return render_template("index.html")


# Generate structured status
@app.route("/generate", methods=["POST"])
def generate_status():
    data = request.json
    raw_text = data["text"].lower()

    completed = []
    planned = []
    blockers = []

    lines = raw_text.split("\n")

    for line in lines:
        if "today" in line or "completed" in line:
            completed.append(line)
        elif "tomorrow" in line or "plan" in line:
            planned.append(line)
        elif "issue" in line or "block" in line:
            blockers.append(line)

    return jsonify({
        "completed": completed,
        "planned": planned,
        "blockers": blockers
    })


# Save structured status
@app.route("/save", methods=["POST"])
def save_status():
    data = request.json

    conn = get_db_connection()
    conn.execute(
        "INSERT INTO status_updates (completed, planned, blockers) VALUES (?, ?, ?)",
        (data["completed"], data["planned"], data["blockers"])
    )
    conn.commit()
    conn.close()

    return jsonify({"message": "Saved successfully"})


# Get saved records
@app.route("/get_all", methods=["GET"])
def get_all():
    conn = get_db_connection()
    rows = conn.execute("SELECT * FROM status_updates ORDER BY id DESC").fetchall()
    conn.close()

    return jsonify([dict(row) for row in rows])


if __name__ == "__main__":
    app.run(debug=True)