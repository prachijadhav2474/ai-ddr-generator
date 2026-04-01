from groq import Groq
import os
import json


client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_ddr_json(inspection_text, thermal_text):
    prompt = f"""
Generate a Detailed Diagnostic Report (DDR) in STRICT JSON format.

Format:
{{
  "summary": "...",
  "observations": [
    {{
      "area": "...",
      "issue": "...",
      "cause": "...",
      "severity": "HIGH/MEDIUM/LOW"
    }}
  ],
  "root_cause": "...",
  "recommendations": ["...", "..."]
}}

Inspection:
{inspection_text}

Thermal:
{thermal_text}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",  # ✅ UPDATED MODEL
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
    )

    return response.choices[0].message.content