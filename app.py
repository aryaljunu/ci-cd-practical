import os
import psycopg2
from flask import Flask, jsonify

app = Flask(__name__)

def get_db_connection():
    return psycopg2.connect(
        host="db",
        database=os.environ.get("POSTGRES_DB"),
        user=os.environ.get("POSTGRES_USER"),
        password=os.environ.get("POSTGRES_PASSWORD")
    )

@app.route("/")
def index():
    return jsonify({"status": "running", "message": "Hello from Flask web service behind Nginx!"})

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
