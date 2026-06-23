from flask import Blueprint, request, jsonify
from services.pipeline import TeamFormationPipeline
from database.db import get_connection

team_bp = Blueprint("team_bp", __name__)


@team_bp.route("/generate-teams", methods=["POST"])
def create_teams():
    data = request.get_json(silent=True) or {}
    theme = data.get("theme")

    pipeline = TeamFormationPipeline(theme=theme)
    results = pipeline.run()
    return jsonify({"teams": results})


@team_bp.route("/teams", methods=["GET"])
def get_teams():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM teams").fetchall()
    conn.close()
    return jsonify({"teams": [dict(r) for r in rows]})


@team_bp.route("/team/<int:team_id>", methods=["GET"])
def get_team_details(team_id):
    conn = get_connection()

    team = conn.execute("SELECT * FROM teams WHERE id = ?", (team_id,)).fetchone()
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
    judge = conn.execute(
        "SELECT * FROM judge_results WHERE team_id = ?", (team_id,)
    ).fetchone()

    conn.close()

    if not team:
        return jsonify({"error": "Team not found"}), 404

    return jsonify({
        "team": dict(team),
        "members": [dict(m) for m in members],
        "project": dict(project) if project else None,
        "judge": dict(judge) if judge else None,
    })