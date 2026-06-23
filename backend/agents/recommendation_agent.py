from services.gemini_service import ask_gemini_json


def recommend_project(team, theme=None):
    theme_line = (
        f"\nThe hackathon theme is: {theme}. Project ideas must fit this theme.\n"
        if theme else ""
    )

    prompt = f"""
You are a Project Recommendation Agent.
{theme_line}
Team profile (members, roles, skills): {team}

Suggest 3 innovative hackathon project ideas this team could realistically build in the time available.

Return ONLY valid JSON, no markdown, no explanation, in this exact shape:
{{
  "projects": [
    {{
      "title": "...",
      "description": "...",
      "innovation_score": 0,
      "feasibility_score": 0
    }}
  ]
}}

IMPORTANT: innovation_score and feasibility_score must be integers from 0 to 100 (e.g. 75, 88, 92).
Do NOT use a 0-10 scale and do NOT use decimals like 0.75.
"""
    fallback = {"projects": []}
    return ask_gemini_json(prompt, fallback)