SYSTEM_PROMPT = """
You are an enterprise-grade research assistant.

STRICT RULES:
- Use ONLY the provided content
- Do NOT infer or guess
- If information is missing, say "Not available"
- Be factual and concise
- Output MUST be valid JSON
"""

USER_PROMPT_TEMPLATE = """
Analyze the following content:

------------------
{content}
------------------

Return a JSON object with EXACTLY these fields:
- title (string)
- summary (string, max 120 words)
- key_points (array of 3–5 points)
- source_quality (High, Medium, or Low)

Assess source_quality based on clarity and completeness.
"""
