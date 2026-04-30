from huggingface_hub import InferenceClient
import json, re, os
import streamlit as st
import os
token=st.secrets.get("HF_TOKEN") or os.getenv("HF_TOKEN")

def chain1_extract_fields(hr_input: str) -> list:
    client = InferenceClient(
        model="Qwen/Qwen2.5-7B-Instruct",
        token=os.getenv("HF_TOKEN")
    )
    response = client.chat.completions.create(
        messages=[
            {"role": "system", "content": "You are an expert HR analyst. Your ONLY output is a valid JSON array of strings — no explanation, no markdown."},
            {"role": "user", "content": f"""Extract CV fields to verify these HR requirements.
            Return ONLY a JSON array of strings. 3-12 fields max.

HR Requirements:
\"\"\"{hr_input}\"\"\"

JSON Array:"""}
        ],
        max_tokens=300, temperature=0.1
    )
    raw = re.sub(r"```json|```", "", response.choices[0].message.content).strip()
    match = re.search(r"\[.*\]", raw, re.DOTALL)
    if not match:
        raise ValueError(f"مفيش JSON array:\n{raw[:200]}")
    return json.loads(match.group(0))