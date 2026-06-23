from services.gemini_service import ask_gemini_json


def assign_roles(members):
    prompt = f"""
You are a Role Assignment Agent.

Team members: {members}

Assign each member one role from this list, based on their skills and personality:
Team Lead, AI Engineer, Backend Developer, Frontend Developer, UI/UX Designer, Research Lead, Presentation Lead

Return ONLY valid JSON, no markdown, no explanation, in this exact shape:
{{
  "assignments": {{
    "1": "Team Lead",
    "2": "AI Engineer"
  }}
}}

IMPORTANT: each value in "assignments" must be a PLAIN STRING role name only
(e.g. "Team Lead"). Do NOT return an object or nested fields like confidence
or reason as the value — just the role name itself as a string.
"""
    fallback = {"assignments": {}}
    return ask_gemini_json(prompt, fallback)