from services.gemini_service import ask_gemini_json


def analyze_personality(answers):
    prompt = f"""
You are a Personality Analysis Agent.

Quiz answers: {answers}

Classify the participant as one of: Leader, Builder, Researcher, Presenter, Designer, Hybrid.

Return ONLY valid JSON, no markdown, no explanation, in this exact shape:
{{
  "personality": "...",
  "confidence": 0
}}
"""
    fallback = {"personality": "Hybrid", "confidence": 50}
    return ask_gemini_json(prompt, fallback)