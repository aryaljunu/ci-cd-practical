import os
import psycopg2
from flask import Flask, jsonify, request, render_template_string

app = Flask(__name__)

def get_db_connection():
    return psycopg2.connect(
        host="db",
        database=os.environ.get("POSTGRES_DB"),
        user=os.environ.get("POSTGRES_USER"),
        password=os.environ.get("POSTGRES_PASSWORD")
    )

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head><title>Flask + PostgreSQL Message Board</title></head>
<body style="font-family: sans-serif; max-width: 500px; margin: 40px auto;">
  <h2>Send a Message (Saved in PostgreSQL)</h2>
  <form method="POST">
    <input type="text" name="text" placeholder="Type your message..." required style="padding: 8px; width: 70%;">
    <button type="submit" style="padding: 8px 16px;">Send</button>
  </form>
  <ul>
    {% for note in notes %}
      <li>{{ note[1] }}</li>
    {% endfor %}
  </ul>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS notes (id SERIAL PRIMARY KEY, text VARCHAR(100));")
    if request.method == "POST":
        msg = request.form.get("text", "").strip()
        if msg:
            cur.execute("INSERT INTO notes (text) VALUES (%s);", (msg,))
    conn.commit()
    cur.execute("SELECT id, text FROM notes ORDER BY id DESC;")
    notes = cur.fetchall()
    cur.close()
    conn.close()
    return render_template_string(HTML_PAGE, notes=notes)

@app.route("/db")
def db_version():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT version();")
    version = cur.fetchone()[0]
    cur.close()
    conn.close()
    return jsonify({"database_version": version})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
