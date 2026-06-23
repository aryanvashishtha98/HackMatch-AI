from services.gemini_service import ask_gemini_json


def analyze_skill(participant):
    prompt = f"""
You are a Skill Analysis Agent for a hackathon team-formation platform.

Participant skills: {participant['skills']}
Experience level: {participant['experience']}

Return ONLY valid JSON, no markdown, no explanation, in this exact shape:
{{
  "strengths": ["..."],
  "weaknesses": ["..."],
  "recommended_role": "...",
  "confidence": 0
}}
"""
    fallback = {
        "strengths": [],
        "weaknesses": [],
        "recommended_role": participant.get("preferred_role", "Developer"),
        "confidence": 50,
    }
    return ask_gemini_json(prompt, fallback)