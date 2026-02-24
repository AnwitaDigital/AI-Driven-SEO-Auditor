"""Streamlit UI: enter URL, run audit, view or export report."""

import json
import os

import streamlit as st

from auditor import run_audit
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="AI SEO Auditor", layout="centered")
st.title("AI-Driven SEO Auditor")
st.caption("Analyze a URL and get semantic keyword suggestions from an LLM.")

url = st.text_input("URL to audit", placeholder="https://example.com/page")
topic = st.text_input("Focus topic (optional)", placeholder="e.g. organic gardening")
keywords_str = st.text_input("Existing/target keywords, comma-separated (optional)", placeholder="keyword1, keyword2")

if st.button("Run audit"):
    if not url or not url.strip():
        st.error("Enter a URL.")
    else:
        api_key = os.environ.get("OPENAI_API_KEY")
        if not api_key:
            st.error("Set OPENAI_API_KEY in .env")
        else:
            with st.spinner("Fetching page and analyzing..."):
                existing = [k.strip() for k in keywords_str.split(",")] if keywords_str else None
                try:
                    report = run_audit(
                        url.strip(),
                        topic=topic.strip() or None,
                        existing_keywords=existing,
                        api_key=api_key,
                    )
                except Exception as e:
                    st.exception(e)
                    st.stop()

            meta = report.pop("_meta", {})
            st.success(f"Audit complete: **{meta.get('title', url)}**")

            for section in ["observed_keywords", "suggested_semantic_keywords", "long_tail_suggestions", "questions_to_target", "improvement_notes"]:
                data = report.get(section, [])
                if not data:
                    continue
                st.subheader(section.replace("_", " ").title())
                if isinstance(data, list):
                    for item in data:
                        if isinstance(item, dict):
                            st.json(item)
                        else:
                            st.write("- ", item)
                else:
                    st.write(data)

            st.divider()
            raw = json.dumps({**report, "_meta": meta}, indent=2)
            st.download_button("Download report (JSON)", raw, file_name="seo-audit-report.json", mime="application/json")
