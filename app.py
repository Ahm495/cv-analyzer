import streamlit as st
import pandas as pd
from llm_chains.chain1 import chain1_extract_fields
from llm_chains.chain2 import extract_cv_text, chain2_parse_cv
from llm_chains.chain3 import chain3_match_and_score

st.set_page_config(page_title="CV Analyzer", page_icon="🤖", layout="wide")
st.title("🤖 CV Analyzer")
st.markdown("حلل مدى تطابق أكتر من CV مع متطلبات الـ HR ورتّبهم حسب الـ Score!")
st.divider()

# ── Step 1: HR Input ─────────────────────────────────────
st.subheader("1️⃣ رسالة الـ HR")
hr_input = st.text_area("اكتب رسالة الـ HR", height=150, label_visibility="collapsed")

if st.button("🔍 حلل الشروط", type="primary", use_container_width=True):
    if not hr_input.strip():
        st.warning("⚠️ اكتب رسالة الـ HR الأول!")
    else:
        with st.spinner("⏳ Chain 1 شغالة..."):
            try:
                fields = chain1_extract_fields(hr_input)
                st.session_state["fields"]   = fields
                st.session_state["hr_input"] = hr_input
                st.session_state.pop("results", None)  # reset لو في نتايج قديمة
            except Exception as e:
                st.error(f"❌ خطأ في Chain 1: {e}")

# ── Step 2: Fields + Upload ──────────────────────────────
if "fields" in st.session_state:
    st.divider()
    st.subheader("2️⃣ الـ Fields المستخرجة")
    cols = st.columns(3)
    for i, f in enumerate(st.session_state["fields"]):
        cols[i % 3].success(f"✅ {f}")

    st.divider()
    st.subheader("3️⃣ ارفع الـ CVs")
    cv_files = st.file_uploader(
        "ارفع ملفات الـ CV (PDF) — ممكن أكتر من واحد",
        type=["pdf"],
        accept_multiple_files=True,   # ← التغيير الأساسي
        label_visibility="collapsed"
    )

    if cv_files and st.button("🚀 حلل الـ CVs", type="primary", use_container_width=True):
        
        results = []
        progress_bar = st.progress(0, text="جاري التحليل...")
        
        for idx, cv_file in enumerate(cv_files):
            status_text = f"⏳ بيحلل: {cv_file.name} ({idx+1}/{len(cv_files)})"
            progress_bar.progress((idx) / len(cv_files), text=status_text)
            
            with st.spinner(status_text):
                try:
                    # Chain 2
                    cv_text = extract_cv_text(cv_file)
                    cv_data = chain2_parse_cv(cv_text, st.session_state["fields"])
                    
                    # Chain 3
                    result  = chain3_match_and_score(st.session_state["hr_input"], cv_data)
                    
                    results.append({
                        "filename": cv_file.name,
                        "result":   result,
                        "cv_data":  cv_data
                    })
                    
                except Exception as e:
                    st.error(f"❌ خطأ في {cv_file.name}: {e}")
        
        progress_bar.progress(1.0, text="✅ خلص التحليل!")
        st.session_state["results"] = results

# ── Step 3: Results ──────────────────────────────────────
if "results" in st.session_state and st.session_state["results"]:
    results = st.session_state["results"]
    
    st.divider()
    st.subheader("📊 الترتيب النهائي")

    # ── جدول الترتيب العام ──────────────────────────────
    ranking_data = []
    for rank, r in enumerate(
        sorted(results, key=lambda x: x["result"].get("score", 0), reverse=True), 1
    ):
        score = r["result"].get("score", 0)
        filled = int(round(score))
        bar    = "█" * filled + "░" * (5 - filled)
        ranking_data.append({
            "الترتيب":  f"{'🥇' if rank==1 else '🥈' if rank==2 else '🥉' if rank==3 else rank}",
            "اسم الملف": r["filename"],
            "Score":    f"{bar}  {score} / 5.0",
            "الملخص":   r["result"].get("summary", "")

        })
    
    st.dataframe(
        pd.DataFrame(ranking_data),
        use_container_width=True,
        hide_index=True
    )

    # ── تفاصيل كل CV ────────────────────────────────────
    st.divider()
    st.subheader("🔍 تفاصيل كل CV")

    sorted_results = sorted(results, key=lambda x: x["result"].get("score", 0), reverse=True)
    tabs = st.tabs([f"{'🥇' if i==0 else '🥈' if i==1 else '🥉' if i==2 else '📄'} {r['filename']}" 
                    for i, r in enumerate(sorted_results)])

    for tab, r in zip(tabs, sorted_results):
        with tab:
            result  = r["result"]
            reqs    = result.get("requirements", [])
            score   = result.get("score", 0)
            summary = result.get("summary", "")

            # جدول التفاصيل
            df = pd.DataFrame([{
                "#":        i + 1,
                "المعيار":  req.get("criterion", ""),
                "الحالة":   req.get("status", ""),
                "الدليل":   (req.get("evidence") or "—")[:60]
            } for i, req in enumerate(reqs)])
            st.dataframe(df, use_container_width=True, hide_index=True)

            # Score
            col1, col2 = st.columns([1, 2])
            with col1:
                st.metric("🏆 Score", f"{score} / 5.0")
            with col2:
                st.progress(score / 5.0)

            st.divider()
            st.subheader("💬 الملخص")
            st.write(summary)       