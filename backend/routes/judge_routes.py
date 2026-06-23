from flask import Blueprint, jsonify
from database.db import get_connection
from agents.judge_agent import judge_team
import json

judge_bp = Blueprint("judge_bp", __name__)


@judge_bp.route("/judge/<int:team_id>", methods=["POST"])
def rejudge(team_id):
    conn = get_connection()

    members = conn.execute(
        """
        SELECT p.*, tm.assigned_role
        FROM team_members tm
        JOIN participants p ON p.id = tm.participant_id
        WHERE tm.team_id = ?
        """,
        (team_id,),
    ).fetchall()
    project = conn.execute(
        "SELECT * FROM project_recommendations WHERE team_id = ?", (team_id,)
    ).fetchone()

    result = judge_team({
        "members": [dict(m) for m in members],
        "project": dict(project) if project else {},
    })

    conn.execute(
        """
        UPDATE judge_results
        SET winning_probability = ?, strengths = ?, weaknesses = ?, recommendations = ?
        WHERE team_id = ?
        """,
        (
            result.get("winning_probability", 0),
            json.dumps(result.get("strengths", [])),
            json.dumps(result.get("weaknesses", [])),
            json.dumps(result.get("recommendations", [])),
            team_id,
        ),
    )
    conn.commit()
    conn.close()

    return jsonify({"result": result})