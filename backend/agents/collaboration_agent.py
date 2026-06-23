from services.gemini_service import ask_gemini_json


def analyze_collaboration(members):
    prompt = f"""
You are a Collaboration Agent.

Analyze the compatibility of this group of hackathon participants
(their skills, experience, and personality types):

{members}

Return ONLY valid JSON, no markdown, no explanation, in this exact shape:
{{
  "compatibility_score": 0,
  "conflicts": ["..."],
  "strengths": ["..."]
}}

IMPORTANT: compatibility_score must be an integer from 0 to 100 (e.g. 75, 88, 92).
Do NOT use a 0-10 scale and do NOT use decimals like 0.75.
"""
    fallback = {"compatibility_score": 70, "conflicts": [], "strengths": []}
    return ask_gemini_json(prompt, fallback)