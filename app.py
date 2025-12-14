# app.py
import streamlit as st
import pandas as pd
import re
from collections import Counter

st.set_page_config(page_title="PM Copilot", layout="centered")

def compute_rice(df):
    required = ["Feature", "Reach", "Impact", "Confidence", "Effort"]
    for col in required:
        if col not in df.columns:
            raise ValueError(f"Missing column: {col}")
    # Ensure numeric
    for col in ["Reach", "Impact", "Confidence", "Effort"]:
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)
    df["RICE"] = (df["Reach"] * df["Impact"] * df["Confidence"]) / df["Effort"].replace(0, 0.0001)
    return df.sort_values("RICE", ascending=False)

def to_markdown_table(df, cols):
    md = "| " + " | ".join(cols) + " |\n"
    md += "| " + " | ".join(["---"] * len(cols)) + " |\n"
    for _, row in df.iterrows():
        md += "| " + " | ".join(str(row[c]) for c in cols) + " |\n"
    return md

def simple_extractive_summary(text, top_n=5):
    # Tokenize sentences by punctuation
    sentences = [s.strip() for s in re.split(r"[.\n;]+", text) if s.strip()]
    # Build keyword frequency
    words = re.findall(r"\b[a-zA-Z]{3,}\b", text.lower())
    stop = set("""the and for with this that from into been have has not are was were your their them our you
    about into over under after before during shall should would could might than then also more less
    on in at of to a an by is it as be we they he she""".split())
    keywords = [w for w in words if w not in stop]
    freq = Counter(keywords)
    # Score sentences by sum of keyword freq
    scored = []
    for s in sentences:
        sw = re.findall(r"\b[a-zA-Z]{3,}\b", s.lower())
        score = sum(freq[w] for w in sw)
        scored.append((score, s))
    top = [s for _, s in sorted(scored, key=lambda x: x[0], reverse=True)[:top_n]]
    return top

def llm_prompt_now_next_later(context_bullets, priorities_md):
    return f"""
You are a product lead writing an executive-ready update.
Inputs:
- Key context bullets:
{chr(10).join(f"- {b}" for b in context_bullets)}
- Priorities (Markdown table):
{priorities_md}

Write a concise Now/Next/Later update:
- Now: 3-5 bullets with impact metrics or milestones, avoid jargon.
- Next: 3 bullets tied to product goals, note dependencies/risks.
- Later: 2 bullets aligned to strategy, no dates, outcome-focused.
- Start with a 2-sentence summary (“TL;DR”).
Tone: crisp, data-first, neutral. Output in Markdown.
"""

def llm_prompt_newsletter(context_bullets):
    return f"""
You are drafting a monthly stakeholder newsletter.
Inputs (meeting notes bullets):
{chr(10).join(f"- {b}" for b in context_bullets)}

Produce:
- Header: Month + Product name
- Highlights: 3-5 bullets with outcomes (numbers > adjectives)
- Risks & asks: bullets with owner + due
- Customer insight spotlight: 1 short story or quote
- What’s next: 3 bullets
Keep it under 250 words. Output in Markdown.
"""

st.title("PM Copilot")

tab1, tab2 = st.tabs(["Prioritize (RICE)", "Update Composer"])

with tab1:
    st.subheader("Upload CSV with columns: Feature, Reach, Impact, Confidence, Effort")
    sample = st.checkbox("Use sample data")
    if sample:
        df = pd.DataFrame({
            "Feature": ["Usage dashboard", "SSO", "Mobile fix latency", "Integration XYZ"],
            "Reach": [500, 300, 800, 200],
            "Impact": [3, 2, 4, 3],
            "Confidence": [0.8, 0.7, 0.9, 0.6],
            "Effort": [10, 8, 6, 12]
        })
    else:
        file = st.file_uploader("Choose CSV", type=["csv"])
        df = None
        if file:
            df = pd.read_csv(file)
    if df is not None:
        try:
            ranked = compute_rice(df.copy())
            st.success("Computed RICE scores.")
            st.dataframe(ranked, use_container_width=True)
            md = to_markdown_table(ranked, ["Feature", "Reach", "Impact", "Confidence", "Effort", "RICE"])
            st.download_button("Download Markdown table", md, file_name="priorities.md")
            st.code(md, language="markdown")
        except Exception as e:
            st.error(str(e))

with tab2:
    st.subheader("Paste meeting notes or weekly updates")
    notes = st.text_area("Raw notes", height=200, placeholder="Paste bullets or paragraphs here...")
    top_n = st.slider("Bullets to extract", 3, 10, 5)
    if notes.strip():
        bullets = simple_extractive_summary(notes, top_n=top_n)
        st.write("Extracted key bullets:")
        for b in bullets:
            st.write(f"- {b}")
        st.divider()
        st.write("Paste the prompts below into your preferred free web LLM chat:")
        priorities_md = st.text_area("Optional: paste Markdown priorities table for context", height=150)
        st.caption("Include the Prioritize tab’s exported table for better updates.")
        st.write("Now/Next/Later prompt:")
        st.code(llm_prompt_now_next_later(bullets, priorities_md or "[no table provided]"))
        st.write("Newsletter prompt:")
        st.code(llm_prompt_newsletter(bullets))
