from services.gemini_service import ask_gemini_json


def judge_team(team, theme="Open Innovation"):

    prompt = f"""
You are an expert Hackathon Judge Agent.

Hackathon Theme:
{theme}

Team Package:
{team}

Evaluate this team as if they are participating in a competitive hackathon.

Analyze:

1. Skill Diversity
2. Team Balance
3. Role Coverage
4. Project Innovation
5. Project Feasibility
6. Team Compatibility
7. Theme Alignment
8. Execution Potential
9. Presentation Potential
10. Winning Potential

Return ONLY valid JSON.

Required Format:

{{
  "winning_probability": 85,

  "theme_alignment_score": 92,

  "strengths": [
    "..."
  ],

  "weaknesses": [
    "..."
  ],

  "recommendations": [
    "..."
  ],

  "judge_summary":
  "Short overall explanation."
}}

Rules:

winning_probability:
0-100

theme_alignment_score:
0-100

Use integer values only.

No markdown.
No explanation outside JSON.
"""

    fallback = {
        "winning_probability": 70,
        "theme_alignment_score": 75,
        "strengths": [
            "Balanced team composition"
        ],
        "weaknesses": [
            "Limited project validation"
        ],
        "recommendations": [
            "Improve project scope definition"
        ],
        "judge_summary":
        "Team has reasonable hackathon potential."
    }

    return ask_gemini_json(
        prompt,
        fallback
    )