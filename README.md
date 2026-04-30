# 🤖 CV Analyzer — HR Match System

> Automatically analyze and rank multiple CVs against HR requirements using LLM-powered chains.

---

## 📽️ Demo

<!-- بعد ما ترفع الفيديو على YouTube، استبدل الرابط ده -->
[![Demo Video](https://img.shields.io/badge/▶_Watch_Demo-FF0000?style=for-the-badge&logo=youtube&logoColor=white)](https://youtu.be/_zdc-hohSzs?si=qeGYnFZHJULQ7xZ_)


---

## ✨ Features

- 📋 **Chain 1** — Parses unstructured HR messages and extracts relevant CV fields automatically
- 📄 **Chain 2** — Extracts text from PDF CVs and maps content to each required field
- ⚖️ **Chain 3** — Scores each CV against HR requirements and generates a match report
- 📊 **Multi-CV Ranking** — Upload multiple CVs at once and get them ranked by score
- 🧾 **Detailed Table** — Per-criterion breakdown with evidence from the CV
- 🌐 **Streamlit UI** — Clean, fast web interface

---

## 🏗️ Project Structure

```
cv-analyzer/
│
├── .env                        ← API tokens 
├── .gitignore
├── requirements.txt
├── README.md
│
├── .streamlit/
│   └── config.toml             ← UI theme config
│
├── chains/
│   ├── __init__.py
│   ├── chain1.py               ← HR Input → Fields List
│   ├── chain2.py               ← PDF → Extracted CV Data
│   └── chain3.py               ← CV Data + HR → Score & Report
│
├── app.py                      ← Streamlit App
│
└── assets/
    └── demo.gif                ← Demo GIF 
```

---

## ⚙️ How It Works

```
HR Message (plain text)
        │
        ▼
   [ Chain 1 ]  →  Extracts required fields list
        │
        ▼
   PDF Upload
        │
        ▼
   [ Chain 2 ]  →  Maps CV content to each field
        │
        ▼
   [ Chain 3 ]  →  Scores & ranks CVs vs HR requirements
        │
        ▼
   📊 Ranked Table + Detailed Report
```

---

## 🚀 Getting Started

### 1 — Clone the repo
```bash
git clone https://github.com/Ahm495/cv-analyzer.git
cd cv-analyzer
```

### 2 — Install dependencies
```bash
pip install -r requirements.txt
```

### 3 — Set up your `.env` file
```bash
# .env
HF_TOKEN=your_huggingface_token_here
```
> Get your token from [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)

### 4 — Run the app
```bash
streamlit run app.py
```

Then open `http://localhost:8501` in your browser.

---

## 📦 Requirements

```
streamlit
huggingface-hub
pypdf
python-dotenv
pandas
json-repair
```

---

## 🧠 Model Used

| Component | Model |
|-----------|-------|
| All Chains | `Qwen/Qwen2.5-7B-Instruct` via HuggingFace Inference API |

---

## 📸 Screenshots

| Step | Preview |
|------|---------|
| HR Input + Fields | ![step1](assets/step1.png) |
| CV Upload | ![step2](assets/step2.png) |
| Ranking Table | ![step3](assets/step3.png) |

---

## 🙌 Author

**Ahmed Sherif**
[![GitHub](https://img.shields.io/badge/GitHub-100000?style=flat&logo=github&logoColor=white)](https://github.com/Ahm495)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=flat&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/ahmed-sherif-927497314/?lipi=urn%3Ali%3Apage%3Ad_flagship3_feed%3BVY2WpQM8RM6VJdXHBBwl9w%3D%3D)

---

## 📄 License

MIT License — feel free to use and modify.