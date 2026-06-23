from flask import Blueprint, request, jsonify
from database.db import get_connection
import json

participant_bp = Blueprint("participant_bp", __name__)


@participant_bp.route("/register", methods=["POST"])
def register():
    data = request.json
    conn = get_connection()

    cursor = conn.execute(
        """
        INSERT INTO participants
        (name, skills, experience, interests, preferred_role, personality_answers)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            data["name"],
            data["skills"],
            data["experience"],
            data["interests"],
            data["preferred_role"],
            "",
        ),
    )
    conn.commit()
    participant_id = cursor.lastrowid
    conn.close()

    return jsonify({"message": "Participant added", "id": participant_id})


@participant_bp.route("/quiz/<int:participant_id>", methods=["POST"])
def submit_quiz(participant_id):
    data = request.json
    conn = get_connection()

    conn.execute(
        "UPDATE participants SET personality_answers = ? WHERE id = ?",
        (json.dumps(data["answers"]), participant_id),
    )
    conn.commit()
    conn.close()

    return jsonify({"message": "Quiz submitted"})


@participant_bp.route("/participants", methods=["GET"])
def get_participants():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM participants").fetchall()
    conn.close()
    return jsonify({"participants": [dict(r) for r in rows]})