import json
from database.db import get_connection
from agents.skill_agent import analyze_skill
from agents.personality_agent import analyze_personality
from agents.collaboration_agent import analyze_collaboration
from agents.team_agent import generate_teams
from agents.role_agent import assign_roles
from agents.recommendation_agent import recommend_project
from agents.judge_agent import judge_team


class TeamFormationPipeline:

    def __init__(self, theme=None):
        self.conn = get_connection()
        self.theme = theme

    def run(self):
        self._clear_previous_run()
        participants = self._load_participants()
        self._run_skill_and_personality_agents(participants)
        teams = self._form_teams(participants)

        results = [self._enrich_team(team) for team in teams]

        self.conn.close()
        return results

    def _clear_previous_run(self):
        self.conn.execute("DELETE FROM judge_results")
        self.conn.execute("DELETE FROM project_recommendations")
        self.conn.execute("DELETE FROM team_members")
        self.conn.execute("DELETE FROM teams")
        self.conn.execute("DELETE FROM skill_analysis")
        self.conn.execute("DELETE FROM personality_analysis")
        self.conn.commit()

    def _load_participants(self):
        rows = self.conn.execute("SELECT * FROM participants").fetchall()
        return [dict(row) for row in rows]

    def _run_skill_and_personality_agents(self, participants):
        for p in participants:
            skill_result = analyze_skill(p)
            personality_result = analyze_personality(p["personality_answers"])

            p["skill_analysis"] = skill_result
            p["personality_analysis"] = personality_result

            self.conn.execute(
                """
                INSERT INTO skill_analysis
                (participant_id, strengths, weaknesses, recommended_role, confidence)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    p["id"],
                    json.dumps(skill_result.get("strengths", [])),
                    json.dumps(skill_result.get("weaknesses", [])),
                    skill_result.get("recommended_role", ""),
                    skill_result.get("confidence", 0),
                ),
            )

            self.conn.execute(
                """
                INSERT INTO personality_analysis
                (participant_id, personality_type, confidence)
                VALUES (?, ?, ?)
                """,
                (
                    p["id"],
                    personality_result.get("personality", "Hybrid"),
                    personality_result.get("confidence", 0),
                ),
            )

        self.conn.commit()

    def _form_teams(self, participants):
        result = generate_teams(participants, theme=self.theme)
        teams = result.get("teams", [])

        if not teams:
            teams = self._fallback_round_robin(participants)

        return teams

    def _fallback_round_robin(self, participants, team_size=4):
        teams = []
        for i in range(0, len(participants), team_size):
            chunk = participants[i:i + team_size]
            teams.append({
                "team_name": f"Team {i // team_size + 1}",
                "member_ids": [p["id"] for p in chunk],
            })
        return teams

    def _enrich_team(self, team):
        member_ids = team.get("member_ids", [])
        members = [
            dict(self.conn.execute(
                "SELECT * FROM participants WHERE id = ?", (mid,)
            ).fetchone())
            for mid in member_ids
        ]

        collab = analyze_collaboration(members)
        roles = assign_roles(members)
        project_data = recommend_project({"members": members, "roles": roles}, theme=self.theme)
        judge = judge_team({
            "members": members,
            "roles": roles,
            "project": project_data,
            "compatibility": collab,
        })

        team_id = self._save_team(team, collab, judge)
        self._save_team_members(team_id, members, roles)
        self._save_project(team_id, project_data)
        self._save_judge_result(team_id, judge)

        return {
            "team_id": team_id,
            "team_name": team.get("team_name"),
            "members": members,
            "roles": roles,
            "compatibility": collab,
            "project": project_data,
            "judge": judge,
        }

    def _save_team(self, team, collab, judge):
        cursor = self.conn.execute(
            """
            INSERT INTO teams (team_name, chemistry_score, compatibility_score, winning_probability)
            VALUES (?, ?, ?, ?)
            """,
            (
                team.get("team_name", "Unnamed Team"),
                collab.get("compatibility_score", 0),
                collab.get("compatibility_score", 0),
                judge.get("winning_probability", 0),
            ),
        )
        self.conn.commit()
        return cursor.lastrowid

    @staticmethod
    def _extract_role_string(value):
        """
        The AI is asked for plain strings like 'Team Lead', but LLMs
        sometimes return a nested object instead (e.g. {"role": "Team
        Lead", "confidence": 90}). This pulls a usable string out of
        whatever shape actually comes back, instead of crashing SQLite.
        """
        if isinstance(value, str):
            return value
        if isinstance(value, dict):
            for key in ("role", "assigned_role", "title", "name"):
                if isinstance(value.get(key), str):
                    return value[key]
            for v in value.values():
                if isinstance(v, str):
                    return v
        return "Team Member"

    def _save_team_members(self, team_id, members, roles):
        role_map = roles.get("assignments", {}) if isinstance(roles, dict) else {}
        for m in members:
            raw = role_map.get(str(m["id"]), "Team Member")
            assigned = self._extract_role_string(raw)
            self.conn.execute(
                """
                INSERT INTO team_members (team_id, participant_id, assigned_role)
                VALUES (?, ?, ?)
                """,
                (team_id, m["id"], assigned),
            )
        self.conn.commit()

    def _save_project(self, team_id, project_data):
        ideas = project_data.get("projects", []) if isinstance(project_data, dict) else []
        for idea in ideas[:1]:
            self.conn.execute(
                """
                INSERT INTO project_recommendations
                (team_id, title, description, innovation_score, feasibility_score)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    team_id,
                    idea.get("title", ""),
                    idea.get("description", ""),
                    idea.get("innovation_score", 0),
                    idea.get("feasibility_score", 0),
                ),
            )
        self.conn.commit()

    def _save_judge_result(self, team_id, judge):
        self.conn.execute(
            """
            INSERT INTO judge_results
            (team_id, winning_probability, strengths, weaknesses, recommendations)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                team_id,
                judge.get("winning_probability", 0),
                json.dumps(judge.get("strengths", [])),
                json.dumps(judge.get("weaknesses", [])),
                json.dumps(judge.get("recommendations", [])),
            ),
        )
        self.conn.commit()