from huggingface_hub import InferenceClient
from pypdf import PdfReader
import json, re, os
import streamlit as st
import os
token=st.secrets.get("HF_TOKEN") or os.getenv("HF_TOKEN")

def extract_cv_text(pdf_file) -> str:
    reader = PdfReader(pdf_file)
    return "\n".join(p.extract_text() or "" for p in reader.pages).strip()

def chain2_parse_cv(cv_text: str, fields_list: list) -> dict:
    client = InferenceClient(
        model="Qwen/Qwen2.5-7B-Instruct",
        token=os.getenv("HF_TOKEN")
    )
    response = client.chat.completions.create(
        messages=[
            {"role": "system", "content": "You are a professional CV parser. Your ONLY output is a valid JSON object — no explanation, no markdown."},
            {"role": "user", "content": f"""Extract info from CV for each field below.
- Return ONLY a JSON object
- null if field not found
- arrays for list-type fields

Required Fields: {fields_list}

CV Text:
\"\"\"{cv_text}\"\"\"

JSON Output:"""}
        ],
        max_tokens=3000, temperature=0.1
    )
    from json_repair import repair_json
    raw = re.sub(r"```json|```", "", response.choices[0].message.content).strip()
    match = re.search(r"\{.*\}", raw, re.DOTALL)
    json_str = match.group(0) if match else raw
    return json.loads(repair_json(json_str))