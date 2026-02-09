from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

# Database connection
def get_db_connection():
    conn = sqlite3.connect("status.db")
    conn.row_factory = sqlite3.Row
    return conn

# Create table if not exists
conn = get_db_connection()
conn.execute("""
CREATE TABLE IF NOT EXISTS status_updates (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT,
    title TEXT,
    content TEXT,
    format_type TEXT
)
""")
conn.commit()
conn.close()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/save_status', methods=['POST'])
def save_status():
    data = request.json
    conn = get_db_connection()
    conn.execute(
        "INSERT INTO status_updates (date, title, content, format_type) VALUES (?, ?, ?, ?)",
        (data['date'], data['title'], data['content'], data['format'])
    )
    conn.commit()
    conn.close()
    return jsonify({"message": "Status saved successfully"})

@app.route('/get_status')
def get_status():
    conn = get_db_connection()
    rows = conn.execute("SELECT * FROM status_updates ORDER BY id DESC").fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows])

if __name__ == '__main__':
    app.run(debug=True)