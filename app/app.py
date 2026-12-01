import os
import psycopg2
from flask import Flask, jsonify

app = Flask(__name__)

def db_password():
    path = os.environ.get("DB_PASSWORD_FILE")
    if path:
        with open(path) as f:
            return f.read().strip()
    return os.environ["DB_PASSWORD"]

def db():
    return psycopg2.connect(
        host=os.environ.get("DB_HOST", "database"),
        port=int(os.environ.get("DB_PORT", "5432")),
        dbname=os.environ.get("DB_NAME", "appdb"),
        user=os.environ.get("DB_USER", "app"),
        password=db_password(),
        connect_timeout=3,
    )

@app.get("/health")
def health():
    return jsonify(status="ok")

@app.get("/")
def index():
    try:
        with db() as conn, conn.cursor() as cur:
            cur.execute("SELECT version()")
            return jsonify(db="ok", version=cur.fetchone()[0])
    except Exception as e:
        return jsonify(db="ko", error=str(e)), 500
