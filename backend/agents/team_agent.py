from services.gemini_service import ask_gemini_json


def generate_teams(participants, theme=None):
    theme_line = f"\nHackathon theme: {theme}\n" if theme else ""

    prompt = f"""
You are a Team Formation Agent for a hackathon.
{theme_line}
Participants (each has an id, skills, experience, and analysis):
{participants}

Group these participants into balanced teams of 4-5 people.
Rules:
- Each team should have skill diversity (not all the same role)
- Each team should have at least one Leader-type personality if possible
- Balance experience levels across teams

Return ONLY valid JSON, no markdown, no explanation, in this exact shape:
{{
  "teams": [
    {{
      "team_name": "Team Alpha",
      "member_ids": [1, 2, 3, 4]
    }}
  ]
}}
"""
    fallback = {"teams": []}
    return ask_gemini_json(prompt, fallback)