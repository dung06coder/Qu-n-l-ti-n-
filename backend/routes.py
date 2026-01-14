from flask import Blueprint, request, jsonify
from database import get_connection

bp = Blueprint("routes", __name__)

@bp.route("/add", methods=["POST"])
def add_transaction():
    data = request.json
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO transactions (amount, type, note) VALUES (?, ?, ?)",
        (data["amount"], data["type"], data.get("note", ""))
    )

    conn.commit()
    conn.close()
    return jsonify({"message": "Success"})


@bp.route("/summary")
def summary():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT SUM(amount) FROM transactions WHERE type='income'")
    income = cursor.fetchone()[0] or 0

    cursor.execute("SELECT SUM(amount) FROM transactions WHERE type='expense'")
    expense = cursor.fetchone()[0] or 0

    conn.close()

    return jsonify({
        "income": income,
        "expense": expense,
        "balance": income - expense
    })
