from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
import os

app = Flask(__name__)
CORS(app)  # allow frontend (GitHub Pages) to access API

DB_NAME = "dailyexpense.db"

def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/api/transactions", methods=["GET"])
def get_transactions():
    conn = get_db()
    rows = conn.execute(
        "SELECT * FROM transactions ORDER BY date DESC"
    ).fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows])

@app.route("/api/transactions", methods=["POST"])
def add_transaction():
    data = request.json
    conn = get_db()
    conn.execute(
        """
        INSERT INTO transactions
        (type, amount, category, payment_method, note, date)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            data.get("type"),
            data.get("amount"),
            data.get("category"),
            data.get("payment_method"),
            data.get("note"),
            data.get("date")
        )
    )
    conn.commit()
    conn.close()
    return jsonify({"message": "Transaction added successfully"}), 201

@app.route("/")
def home():
    return jsonify({"status": "Expense backend running"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
