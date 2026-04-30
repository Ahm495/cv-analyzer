from huggingface_hub import InferenceClient
import json, re, os
import streamlit as st
import os
token=st.secrets.get("HF_TOKEN") or os.getenv("HF_TOKEN")

def chain3_match_and_score(hr_input: str, cv_data: dict) -> dict:
    client = InferenceClient(
        model="Qwen/Qwen2.5-7B-Instruct",
        token=os.getenv("HF_TOKEN")
    )
    response = client.chat.completions.create(
        messages=[
            {"role": "system", "content": "You are a strict technical recruiter. Your ONLY output is a valid JSON object — no explanation, no markdown."},
            {"role": "user", "content": f"""Compare HR requirements against CV data.

HR Requirements:
\"\"\"{hr_input}\"\"\"

CV Data:
{json.dumps(cv_data, indent=2, ensure_ascii=False)}

Return ONLY this JSON:
{{
  "requirements": [
    {{
      "criterion": "short description",
      "status": "✅ Met" or "❌ Not Found" or "⚠️ Partial",
      "evidence": "text from CV or null"
    }}
  ],
  "score": <0.0 to 5.0>,
  "summary": "2-3 sentence assessment"
}}

JSON Output:"""}
        ],
        max_tokens=1500, temperature=0.1
    )
    from json_repair import repair_json
    raw = re.sub(r"```json|```", "", response.choices[0].message.content).strip()
    match = re.search(r"\{.*\}", raw, re.DOTALL)
    if not match:
        raise ValueError(f"مفيش JSON:\n{raw[:200]}")
    return json.loads(repair_json(match.group(0)))