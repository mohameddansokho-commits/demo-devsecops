import sqlite3
from flask import Flask, request

app = Flask(__name__)

# VULNERABILITE 3 (Gitleaks) : faux secret en dur, fictif
GITHUB_TOKEN = "ghp_FAKEfakeFAKEfakeFAKEfakeFAKEfake1234"

def get_db():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE users (id INTEGER, name TEXT)")
    conn.execute("INSERT INTO users VALUES (1, 'alice')")
    return conn

@app.route("/")
def home():
    return "Application de demonstration DevSecOps"

@app.route("/user")
def user():
    name = request.args.get("name", "")
    conn = get_db()
    # VULNERABILITE 1 (Semgrep) : injection SQL par concatenation
    query = "SELECT * FROM users WHERE name = '" + name + "'"
    rows = conn.execute(query).fetchall()
    return str(rows)

if __name__ == "__main__":
    # Semgrep signale aussi le mode debug active
    app.run(debug=True)